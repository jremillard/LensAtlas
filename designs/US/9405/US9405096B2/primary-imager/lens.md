# Phone camera lens with four elements, 1.86 mm F/2.4, primary imager

- lens: US9405096B2/primary-imager
- source: US9405096B2
- example: Tables 1 to 8, primary imager, in text.md
- type: phone camera
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.858154
- f_number: 2.413
- half_field_deg: 40.05
- wavelength_um: 0.5461
- reading: AI

## Description

One of the two lenses of a camera module by Heptagon, from the patent "Image sensor modules
including primary high-resolution and secondary imagers". A main camera takes the picture and small
auxiliary cameras beside it, all of the same height, measure the distance of the objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm; the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | plane in front of the stop, without any glass |
| 2 | infinity | 0.015 | air | aperture stop |
| 3 | 1.78771851 | 0.7 | 1.547239 / 55.93 | plastic lens, asphere |
| 4 | -0.798945469 | 0.2193477 | air | asphere |
| 5 | -0.456155684 | 0.379 | 1.644357 / 23.31 | plastic lens, asphere |
| 6 | -1.062717371 | 0.06708561 | air | asphere |
| 7 | 2.212648926 | 0.353 | 1.644357 / 23.31 | plastic lens, asphere |
| 8 | 1.662528854 | 0.06708557 | air | asphere |
| 9 | 0.717204676 | 0.436 | 1.537302 / 55.69 | plastic lens, asphere |
| 10 | 0.842116368 | 0.2082446 | air | asphere |
| 11 | infinity | 0.3 | 1.518723 / 64.17 | cover glass |
| 12 | infinity | 0.15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | -2.991295E-01 | -4.2082126E-01 | -3.6053673E+00 | 0 | 0 | 0 |
| 4 | -1 | -4.1392061E-01 | 2.210383E-01 | -9.5601401E-01 | 0 | 0 | 0 |
| 5 | -1 | 6.6300841E-01 | 8.0122276E-01 | -2.2383053E-01 | 0 | 0 | 0 |
| 6 | -1 | 2.7749396E-01 | -1.4332913E-01 | 6.634148E-01 | 0 | 0 | 0 |
| 7 | -1 | 3.6093422E-01 | -1.9277157E+00 | 2.8468809E+00 | -2.4050601E+00 | 6.0484699E-01 | 0 |
| 8 | -1 | 5.4752217E-02 | -7.2010582E-01 | 8.5243312E-01 | -5.4478282E-01 | 1.5635114E-01 | 0 |
| 9 | -1 | -1.1857992E+00 | 1.0065905E+00 | -7.0869252E-01 | 3.8778321E-01 | -1.0586822E-01 | 8.4956013E-03 |
| 10 | -1 | -7.9559643E-01 | 5.5726202E-01 | -2.5233833E-01 | 5.8308261E-02 | -5.8827675E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length at 546.1 nm |  | 1.858154 | mm | 0.0004 | printed | table 1, effective focal length |
| magnification | lateral magnification |  | -0.00379459 |  | 0.00002 | printed | table 1, paraxial magnification |
| ih | image height of the chief ray, magnitude | 40.05 deg | 1.542 | mm | 0.005 | printed | table 1, 100% IH |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces 3 to 10 are printed with the radius infinity and a coefficient of the square of the
  height. That is a paraboloid: it is given here as the radius 1/(2 a2) with the conic constant -1,
  which is exactly the same shape.
- The patent prints the full data of the design program; the indices are those of table 7 at 546.1
  nm, the main wavelength.
- Rays traced through the stop at 0, 12.06, 22.1, 31.91, 40.05 degrees meet the image at -0.000,
  0.397, 0.755, 1.170, 1.543 mm with a spread of 1.9, 3, 3, 2.8, 2.6 micrometers rms. Printed is an
  image height of 1.542 mm for the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
