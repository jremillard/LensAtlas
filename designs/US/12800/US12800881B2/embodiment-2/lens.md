# Infrared lens, 6 elements, 3.27 mm, f/1.75

- lens: US12800881B2/embodiment-2
- source: US12800881B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 1.75
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.27 mm at f/1.75, with a half field of 58 degrees.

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
| 1 | -4.9884 | 0.974 | 1.594 / 26 | element 1, asphere |
| 2 | 32.7547 | 2.172 | air | asphere |
| 3 | infinity | 0.107 | air | stop |
| 4 | 180.5349 | 1.195 | 1.526 / 56 | element 2, asphere |
| 5 | -3.0825 | 0.05 | air | asphere |
| 6 | -4.5549 | 0.715 | 1.616 / 23.5 | element 3, asphere |
| 7 | -18.797 | 0.377 | air | asphere |
| 8 | 35.9452 | 2.241 | 1.535 / 56 | element 4, asphere |
| 9 | 6.4092 | 0.084 | air | asphere |
| 10 | 3.7847 | 2.5 | 1.535 / 56 | element 5, asphere |
| 11 | -2.7179 | -1.559 | air | asphere |
| 12 | infinity | 1.609 | air |  |
| 13 | 3.0448 | 1.162 | 1.616 / 23.5 | element 6, asphere |
| 14 | 1.694 | 2.686 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.118 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.663527 | 3.37552E-02 | -5.88635E-03 | 9.47694E-04 | -1.08627E-04 | 8.18835E-06 | -3.58425E-07 | 6.93695E-09 |
| 2 | -90 | 3.80937E-02 | -3.3613E-03 | 1.52078E-04 | 1.11266E-04 | -1.05932E-05 | -5.27553E-07 | 0 |
| 4 | -90 | 2.83311E-03 | -2.49598E-03 | 1.19604E-03 | -7.27641E-04 | 0 | 0 | 0 |
| 5 | -3.23038 | -2.20294E-02 | 1.05833E-02 | -8.86108E-03 | 2.38296E-03 | -2.64144E-04 | 0 | 0 |
| 6 | -17.0704 | -4.87829E-02 | 2.0535E-02 | -1.00484E-02 | 2.21161E-03 | -1.36832E-04 | 0 | 0 |
| 7 | -71.0763 | -2.48939E-02 | 9.4998E-03 | -1.93242E-03 | 2.68066E-04 | -1.59384E-05 | 0 | 0 |
| 8 | 83.3976 | -1.73115E-02 | 5.14504E-03 | -7.42874E-04 | 5.32669E-05 | -1.53932E-06 | 0 | 0 |
| 9 | 2.40118 | -9.72736E-02 | 2.87986E-02 | -5.84929E-03 | 7.72038E-04 | -6.45003E-05 | 3.07466E-06 | -6.40818E-08 |
| 10 | -1.01716 | -7.98991E-02 | 2.4763E-02 | -4.79228E-03 | 5.92324E-04 | -4.59599E-05 | 2.02396E-06 | -3.80713E-08 |
| 11 | -0.51578 | 2.57387E-02 | -5.304E-03 | 1.02433E-03 | -1.334E-04 | 1.08399E-05 | -4.94817E-07 | 9.97015E-09 |
| 13 | -1.44139 | -7.63955E-03 | 7.0577E-04 | -2.05674E-04 | 3.28793E-05 | -3.80118E-06 | 2.54019E-07 | -6.68308E-09 |
| 14 | -3.40741 | 4.21582E-03 | -9.05249E-04 | 4.43685E-05 | 3.60116E-07 | -2.75953E-07 | 2.14314E-08 | -5.85887E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.22 | mm | 0.0578 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.78 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.95 | mm | 0.0796 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.97 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.22 | mm | 0.0738 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
