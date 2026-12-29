# Zoom tube lens system, 13 elements, 82.25 to 822.5 mm

- lens: US9429740B2/fig-13
- source: US9429740B2
- example: Fig 13
- type: microscope zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.25 to 822.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom tube lens system by CARL ZEISS MICROSCOPY GMBH from the patent "Telecentric modular zoom
system". It has 13 elements with spherical surfaces only. The focal length is 82.25 to 822.5 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: surface 21.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | a1 | a2 | a3 | a4 |
|---|---|---|---|---|---|
| 1 | 822.5 | 2.05 | 2.41 | 48.81 | 14.86 |
| 2 | 345.45 | 25.44 | 1.6 | 3.93 | 37.16 |
| 3 | 82.25 | 55.31 | 0 | 6.89 | 5.92 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.262 | 5 | 1.64129 / 55.1 | element 1 |
| 2 | -513.243 | 0.1 | air |  |
| 3 | 57.237 | 11.92 | 1.60993 / 56.5 | element 2 |
| 4 | 294.928 | 3.91 | 1.72734 / 29.1 | element 3 |
| 5 | 83.601 | 54.15 | air |  |
| 6 | 67.194 | 5 | 1.60548 / 60.4 | element 4 |
| 7 | 21.267 | 8.71 | air |  |
| 8 | 19.259 | 2.5 | 1.54979 / 62.6 | element 5 |
| 9 | 14.861 | 12.82 | air |  |
| 10 | infinity | 7.05 | air |  |
| 11 | 220.437 | 7 | 1.71615 / 53.6 | element 6 |
| 12 | -31.479 | a1 | air |  |
| 13 | 20.441 | 5.5 | 1.52458 / 59.6 | element 7 |
| 14 | -13.79 | 4 | 1.74705 / 27.6 | element 8 |
| 15 | -26.19 | 11.37 | air |  |
| 16 | -79.829 | 3 | 1.69401 / 54.6 | element 9 |
| 17 | -54.002 | 0.02 | air |  |
| 18 | 33.993 | 3.5 | 1.60548 / 60.4 | element 10 |
| 19 | -5.387 | 1.4 | 1.72794 / 37.7 | element 11 |
| 20 | -22.324 | a2 | air |  |
| 21 | infinity | a3 | air |  |
| 22 | -175.155 | 1 | 1.64254 / 59.9 | element 12 |
| 23 | 5.474 | 2.4 | 1.58482 / 40.5 | element 13 |
| 24 | 17.519 | a4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -822.5 | mm | 8.22 | printed | printed magnification times the 164.5 mm of the reference tube lens |
| f_2 | focal length | position 2 | -345.45 | mm | 6.91 | printed | printed magnification times the 164.5 mm of the reference tube lens |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.16 | mm | 0.173 | printed | printed distance to the image |
| f_3 | focal length | position 3 | -82.25 | mm | 1.65 | printed | printed magnification times the 164.5 mm of the reference tube lens |

## Printed but not compared

- Distance to the image: the paraxial focus is at 15.329, 37.305, 6.0852, printed is 14.86, 37.16,
  5.92.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the first lens group the thicknesses stand one line lower than the radii they belong to: 40.00
  is the distance from the aperture plane to the first surface. The sum of all distances then gives
  the printed overall length of 218.7 mm within 0.3 mm.
- The materials are listed without gaps. They are given here to the lenses in the same order.
- **Doubtful value** `f_1` (calculated 836.67): The table itself gives 836.67, 1.72% from the
  printed value. The magnification is a rounded value.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Surface 21 is the movable aperture BL of the patent, whose diameter changes. The other plane,
  surface 10, is the inner image ZB. An image of the stop lies 40.00 in front of surface 1, in the
  plane BLE.
- Field: the text says that the image has a diameter of at least 11.
