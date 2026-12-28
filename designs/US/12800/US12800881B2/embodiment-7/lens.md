# Infrared lens, 6 elements, 3.39 mm, f/1.75

- lens: US12800881B2/embodiment-7
- source: US12800881B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 1.75
- half_field_deg: 58.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.39 mm at f/1.75, with a half field of 58.2 degrees.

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
- Half field: 58.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.5598 | 0.894 | 1.536 / 56.1 | element 1, asphere |
| 2 | 17.502 | 1.571 | air | asphere |
| 3 | infinity | 0.085 | air | stop |
| 4 | 84.0011 | 1.504 | 1.535 / 56 | element 2, asphere |
| 5 | -2.8127 | 0.085 | air | asphere |
| 6 | -4.0097 | 0.558 | 1.616 / 23.5 | element 3, asphere |
| 7 | 21.391 | 0.337 | air | asphere |
| 8 | 7.9475 | 2.452 | 1.535 / 56 | element 4, asphere |
| 9 | 6.2684 | 0.101 | air | asphere |
| 10 | 3.7287 | 2.5 | 1.535 / 56 | element 5, asphere |
| 11 | -2.7037 | -1.538 | air | asphere |
| 12 | infinity | 1.588 | air |  |
| 13 | 3.8011 | 1.44 | 1.616 / 23.5 | element 6, asphere |
| 14 | 1.9146 | 2.5 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.739724 | 4.52688E-02 | -9.87283E-03 | 2.00174E-03 | -2.91274E-04 | 2.77401E-05 | -1.53001E-06 | 3.72626E-08 |
| 2 | -90 | 5.65592E-02 | -5.13497E-03 | -5.71009E-04 | 1.02903E-03 | -2.33749E-04 | 1.62339E-05 | 0 |
| 4 | 3.22792 | 6.10188E-03 | -1.88269E-03 | 7.09299E-04 | -5.97071E-04 | 0 | 0 | 0 |
| 5 | -2.43614 | -3.25564E-02 | 1.68283E-02 | -9.33989E-03 | 1.85584E-03 | -1.4166E-04 | 0 | 0 |
| 6 | -8.72299 | -6.01902E-02 | 3.03923E-02 | -1.26951E-02 | 2.08694E-03 | -6.12824E-05 | 0 | 0 |
| 7 | 83.0835 | -2.99222E-02 | 1.60233E-02 | -4.84101E-03 | 7.59765E-04 | -4.85518E-05 | 0 | 0 |
| 8 | 2.68745 | -1.5461E-02 | 4.87544E-03 | -9.36635E-04 | 8.7081E-05 | -3.12714E-06 | 0 | 0 |
| 9 | 2.35261 | -9.3251E-02 | 2.72553E-02 | -5.65148E-03 | 8.11773E-04 | -7.6643E-05 | 4.15531E-06 | -9.68944E-08 |
| 10 | -1.08763 | -7.95035E-02 | 2.29228E-02 | -4.2366E-03 | 5.26008E-04 | -4.25396E-05 | 1.98999E-06 | -4.02274E-08 |
| 11 | -0.513108 | 1.85629E-02 | -2.67431E-03 | 4.04299E-04 | -4.29334E-05 | 3.23395E-06 | -1.53354E-07 | 3.56111E-09 |
| 13 | -0.78476 | -9.23438E-03 | 2.17019E-03 | -5.69148E-04 | 8.93273E-05 | -8.78839E-06 | 4.80803E-07 | -1.08534E-08 |
| 14 | -3.85329 | 2.98155E-03 | 1.92664E-04 | -1.4556E-04 | 3.06268E-05 | -4.15032E-06 | 2.97944E-07 | -8.37623E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.65 | mm | 0.0532 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.12 | mm | 0.041 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -112.92 | mm | 0.903 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.83 | mm | 0.0706 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
