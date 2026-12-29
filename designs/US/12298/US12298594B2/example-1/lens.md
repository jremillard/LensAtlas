# Microscope objective, 13 elements, 3 mm

- lens: US12298594B2/example-1
- source: US12298594B2
- example: Example 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.1934
- reading: program

## Description

A microscope objective by KYOCERA SOC Corporation from the patent "Objective lens". It has 13
elements with spherical surfaces only. The focal length is 3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 193.4 nm. The patent gives no Abbe numbers.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.1.
- Field: image heights up to 0.09.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17.61258 | air |  |
| 2 | infinity | -17.61258 | air |  |
| 3 | -30.23596 | 2.5509 | 1.50135 | element 1 |
| 4 | 15.56829 | 21.66693 | air |  |
| 5 | 361.14864 | 3.18863 | 1.50135 | element 2 |
| 6 | -17.92609 | 0.38264 | air |  |
| 7 | 34.12808 | 2.5509 | 1.56026 | element 3 |
| 8 | 12.12313 | 24.06446 | air |  |
| 9 | -14.29305 | 3.82635 | 1.56026 | element 4 |
| 10 | -22.28283 | 21.42547 | air |  |
| 11 | -27.18939 | 3.82635 | 1.56026 | element 5 |
| 12 | 170.60669 | 2.8337 | air |  |
| 13 | -162.792 | 8.29043 | 1.50135 | element 6 |
| 14 | -34.12808 | 0.38264 | air |  |
| 15 | 440.08937 | 7.6527 | 1.50135 | element 7 |
| 16 | -74.57223 | 0.38264 | air |  |
| 17 | 80.06956 | 8.92815 | 1.50135 | element 8 |
| 18 | -173.59835 | 0.38264 | air |  |
| 19 | 103.56958 | 3.82635 | 1.56026 | element 9 |
| 20 | 40.51639 | 2.82213 | air |  |
| 21 | 52.7521 | 9.54037 | 1.50135 | element 10 |
| 22 | -399.12147 | 0.38264 | air |  |
| 23 | 39.38525 | 8.95366 | 1.50135 | element 11 |
| 24 | 147.66752 | 0.38264 | air |  |
| 25 | 23.82242 | 8.55827 | 1.50135 | element 12 |
| 26 | 39.53815 | 0.38264 | air |  |
| 27 | 15.89263 | 8.7751 | 1.56026 | element 13 |
| 28 | 28.1837 | 9.87534 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.87534 | mm | 0.0395 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of
  0.85.
- Field: the patent prints a field of view with the diameter 0.18.
