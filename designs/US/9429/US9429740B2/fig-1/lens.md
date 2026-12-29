# Zoom tube lens system, 11 elements, 82.25 to 806.05 mm

- lens: US9429740B2/fig-1
- source: US9429740B2
- example: Fig 1
- type: microscope zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.25 to 806.05
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom tube lens system by CARL ZEISS MICROSCOPY GMBH from the patent "Telecentric modular zoom
system". It has 11 elements with spherical surfaces only. The focal length is 82.25 to 806.05 mm.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: an entrance pupil diameter of 20 at the strongest magnification.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | a1 | a2 | a3 | a4 | a5 |
|---|---|---|---|---|---|---|
| 1 | 806.05 | 104.97 | 26.74 | 15.21 | 9.72 | 32.45 |
| 2 | 263.2 | 116.96 | 21.56 | 34.48 | 8.98 | 7.2 |
| 3 | 82.25 | 74.54 | 35.9 | 68.44 | 7.95 | 2.25 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.338 | 5.6 | 1.49846 / 62 | element 1 |
| 2 | -39.524 | 3 | 1.56082 / 41 | element 2 |
| 3 | -613.122 | a1 | air |  |
| 4 | 67.313 | 6 | 1.49846 / 62 | element 3 |
| 5 | -22.548 | 3 | 1.79196 / 35.7 | element 4 |
| 6 | -41.269 | a2 | air |  |
| 7 | infinity | a3 | air |  |
| 8 | -39.524 | 3 | 1.79192 / 18.7 | element 5 |
| 9 | -13.724 | 0.1 | air |  |
| 10 | 23.376 | 3.2 | 1.49846 / 62 | element 6 |
| 11 | -8.786 | 3 | 1.91048 / 23.1 | element 7 |
| 12 | 150.56 | 4.25 | air |  |
| 13 | 20.834 | 2.3 | 1.49846 / 62 | element 8 |
| 14 | -14.539 | a4 | air |  |
| 15 | infinity | a5 | air |  |
| 16 | -6.541 | 2 | 1.88815 / 30.5 | element 9 |
| 17 | -4.157 | 1.5 | 1.49846 / 62 | element 10 |
| 18 | 5.309 | 20.19 | air |  |
| 19 | 31.395 | 3.9 | 1.62508 / 40.2 | element 11 |
| 20 | -31.395 | 15.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -806.05 | mm | 8.22 | printed | printed magnification times the 164.5 mm of the reference tube lens |
| f_2 | focal length | position 2 | -263.2 | mm | 5.26 | printed | printed magnification times the 164.5 mm of the reference tube lens |
| f_3 | focal length | position 3 | -82.25 | mm | 1.65 | printed | printed magnification times the 164.5 mm of the reference tube lens |

## Printed but not compared

- Distance to the image: the paraxial focus is at 12.334, 13.765, 15.743, printed is 15.62.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the first lens group the thicknesses stand one line lower than the radii they belong to: 40.50
  is the distance from the aperture plane to the first surface. The sum of all distances then gives
  the printed overall length of 265.7 mm.
- The materials are listed without gaps. They are given here to the lenses in the same order.
- **Doubtful value** `f_1` (calculated 824.39): The table itself gives 824.39, 2.28% from the
  printed value. The magnification is a rounded value.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Surface 15 is the movable aperture BL of the patent, whose diameter changes. The other plane,
  surface 7, is the inner image ZB. An image of the stop lies 40.50 in front of surface 1, in the
  plane BLE.
- Field: the text says that the image has a diameter of at least 11.
- Aperture: the text prints 20 as the largest diameter in the plane BLE, where the image of the stop
  is.
