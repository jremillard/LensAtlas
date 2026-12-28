# Infrared lens, 6 elements, 3.36 mm, f/1.75

- lens: US12800881B2/embodiment-5
- source: US12800881B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 1.75
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.36 mm at f/1.75, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.412 | 0.791 | 1.594 / 26 | element 1, asphere |
| 2 | -40.1998 | 2.3 | air | asphere |
| 3 | infinity | 0.148 | air | stop |
| 4 | -52.6316 | 0.872 | 1.526 / 56 | element 2, asphere |
| 5 | -3.7984 | 0.05 | air | asphere |
| 6 | -7.5311 | 0.4 | 1.664 / 16.3 | element 3, asphere |
| 7 | 21.2404 | 0.592 | air | asphere |
| 8 | 8.2984 | 2.747 | 1.54 / 44.8 | element 4, asphere |
| 9 | 6.5774 | 0.077 | air | asphere |
| 10 | 3.8435 | 2.392 | 1.535 / 56 | element 5, asphere |
| 11 | -2.7233 | -1.329 | air | asphere |
| 12 | infinity | 1.379 | air |  |
| 13 | 3.04 | 1.251 | 1.625 / 21.8 | element 6, asphere |
| 14 | 1.6204 | 2.673 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.280455 | 3.52802E-02 | -6.02537E-03 | 9.43244E-04 | -1.05232E-04 | 7.75806E-06 | -3.32517E-07 | 6.32513E-09 |
| 2 | 90 | 3.48517E-02 | -3.18338E-03 | -4.23563E-05 | 1.51688E-04 | -2.6102E-05 | 1.62049E-06 | 0 |
| 4 | 90 | -1.30698E-03 | -1.91554E-03 | 8.3904E-04 | -7.3911E-04 | 0 | 0 | 0 |
| 5 | -2.09211 | -1.99615E-02 | -1.95147E-03 | 3.11402E-03 | -2.15777E-03 | 3.25147E-04 | 0 | 0 |
| 6 | -17.8037 | -3.95631E-02 | 5.34366E-03 | 1.62538E-03 | -1.67222E-03 | 3.30579E-04 | 0 | 0 |
| 7 | 90 | -2.77728E-02 | 7.97413E-03 | -1.52916E-03 | 2.25182E-04 | -1.92499E-05 | 0 | 0 |
| 8 | 1.72469 | -1.26752E-02 | 1.42924E-03 | -4.80185E-05 | -1.86855E-06 | 1.45251E-07 | 0 | 0 |
| 9 | 2.31387 | -9.07553E-02 | 2.39627E-02 | -4.35011E-03 | 5.25419E-04 | -4.12591E-05 | 1.88857E-06 | -3.77507E-08 |
| 10 | -0.758606 | -7.49305E-02 | 2.03837E-02 | -3.41628E-03 | 3.74227E-04 | -2.63464E-05 | 1.06827E-06 | -1.8657E-08 |
| 11 | -0.537799 | 2.47791E-02 | -4.30052E-03 | 6.8749E-04 | -6.99364E-05 | 4.42991E-06 | -1.65358E-07 | 3.05393E-09 |
| 13 | -1.33661 | -9.87532E-03 | 1.76615E-03 | -4.73442E-04 | 7.21734E-05 | -7.01779E-06 | 3.92252E-07 | -9.1442E-09 |
| 14 | -3.2729 | 4.19816E-03 | -2.7692E-04 | -1.87983E-04 | 4.16616E-05 | -4.21199E-06 | 2.18675E-07 | -4.70629E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.74 | mm | 0.0619 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -133.39 | mm | 1.07 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
