# Small auxiliary camera lens with three elements, 0.75 mm F/3.3, secondary imager

- lens: US9405096B2/secondary-imager
- source: US9405096B2
- example: Tables 9 to 16, secondary imager, in text.md
- type: phone camera
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.7519028
- f_number: 3.269
- wavelength_um: 0.6
- reading: AI

## Description

One of the two lenses of a camera module by Heptagon, from the patent "Image sensor modules
including primary high-resolution and secondary imagers". A main camera takes the picture and small
auxiliary cameras beside it, all of the same height, measure the distance of the objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 600 nm; the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.6425.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | plane in front of the stop, without any glass |
| 2 | infinity | 0.09 | air | aperture stop |
| 3 | 3.886472 | 0.509 | 1.534418 / 55.69 | plastic lens, asphere |
| 4 | -0.5782696 | 0.06487581 | air | asphere |
| 5 | -0.5383768 | 0.303 | 1.636259 / 23.31 | plastic lens, asphere |
| 6 | -1.698374 | 0.05130877 | air | asphere |
| 7 | 0.713348 | 0.565 | 1.534418 / 55.69 | plastic lens, asphere |
| 8 | -0.7618981 | 0.04783424 | air | asphere |
| 9 | infinity | 0.3 | 1.516296 / 64.17 | cover glass |
| 10 | infinity | 0.15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -8.2149538E+00 | 3.5750983E+02 | -1.6774664E+04 | 3.6859259E+05 | -3.0381415E+06 |
| 4 | 0 | -2.0095362E+01 | 2.923116E+02 | -2.2658684E+03 | 9.3770861E+03 | -1.3967822E+04 |
| 5 | 0 | -1.5043092E+01 | 1.5553925E+02 | -4.9380101E+02 | 6.108048E+02 | 0 |
| 6 | 0 | 2.4006246E+00 | -3.3994105E+01 | 1.1961178E+02 | -1.3314971E+02 | 0 |
| 7 | 0 | 1.0814679E+00 | -8.958408E+00 | 2.5738143E+01 | -4.3208755E+01 | 1.662109E+01 |
| 8 | 0 | 6.4830739E-01 | 2.4821305E+01 | -1.021503E+02 | 1.5658618E+02 | -8.5760241E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length at 600 nm |  | 0.7519028 | mm | 0.0004 | printed | table 9, effective focal length |
| magnification | lateral magnification |  | -0.001502971 |  | 0.0001 | printed | table 9, paraxial magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the full data of the design program; the indices are those of table 15 at 600
  nm, the main wavelength.
- Rays traced through the stop at 0, 15, 25, 35, 40 degrees meet the image at -0.000, 0.202, 0.355,
  0.533, 0.625 mm with a spread of 0.8, 3.4, 1.6, 1.1, 1.1 micrometers rms. The largest image height
  printed is 0.6425 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
