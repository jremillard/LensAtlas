# Projection television lens with liquid cooling, 136.04 mm F/1.2, example 1

- lens: US5048940A/example-1
- source: US5048940A
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.04
- f_number: 1.2
- half_field_deg: 20.33
- magnification: -0.14493
- wavelength_um: 0.543
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Konica. The last lens
touches the liquid that cools the tube, so there is no air between them. Plastic lenses with
aspheres correct the large field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1025.186 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.33 degrees.
- Image: surface 17, sphere with the radius 350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.948 | 14.5 | 1.71641/53.8 |  |
| 2 | -546.392 | 1 | air |  |
| 3 | 89.614 | 15 | 1.69686/53.2 |  |
| 4 | 208.355 | 10.5 | air |  |
| 5 | -1240.869 | 4 | 1.70490/30.1 |  |
| 6 | 80.252 | 56 | air |  |
| 7 | 106.064 | 26 | 1.59161/61.2 |  |
| 8 | -106.005 | 3.5 | 1.62443/36.3 |  |
| 9 | -227.343 | 36.5 | air |  |
| 10 | 570.401 | 7.5 | 1.49425/55 | asphere |
| 11 | -234.462 | 23.73 | air | asphere |
| 12 | -107.275 | 5 | 1.49425/55 | asphere |
| 13 | -171.011 | 7.84 | air | asphere |
| 14 | -218.627 | 3.2 | 1.62443/36.3 |  |
| 15 | infinity | 15.8 | 1.41000 | cooling liquid |
| 16 | infinity | 12.47 | 1.54230 | face plate of the tube |
| 17 | 350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -7.3581E-07 | -3.665E-11 | 8.494E-16 | -1.6146E-18 |
| 11 | 0 | -6.23466E-07 | 2.01301E-11 | 6.3016E-14 | -1.17301E-17 |
| 12 | 0.593475 | -7.1072E-07 | 2.96041E-10 | 1.39995E-13 | -4.62997E-17 |
| 13 | 4.8243 | 2.5996E-07 | 5.7465E-11 | 1.06246E-13 | -1.60195E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.04 | mm | 0.544 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radius of the phosphor (surface 17) without a sign, 350.0. In the other
  examples it is negative or almost flat; it is kept as printed. The text asks for f/R between -0.95
  and -0.01, so -350 is probably meant.
- The object is the screen. Its distance is calculated from the printed magnification 6.9; the
  picture then lies 12.80 behind the last surface, the patent prints 12.47 (this lens is so fast and
  the liquid so thick that the best focus is not the paraxial one).
- The picture tube has a curved phosphor: the last printed surface (17) is the image surface with
  the radius 350.
- Wavelength: the index column is headed n543, the green light of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
