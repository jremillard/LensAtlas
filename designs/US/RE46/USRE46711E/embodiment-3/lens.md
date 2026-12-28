# Miniature camera lens, 7 elements, 5.2 mm, f/2.2

- lens: USRE46711E/embodiment-3
- source: USRE46711E
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.2
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.2 mm at f/2.2, with a
half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.247 | air | stop |
| 2 | 2.76709 | 0.539 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.6652 | 0.099 | air | asphere |
| 4 | 5.0448 | 0.27 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.2593 | 0.368 | air | asphere |
| 6 | 10.9203 | 0.462 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.8022 | 0.085 | air | asphere |
| 8 | 3.9894 | 0.419 | 1.544 / 55.9 | element 4, asphere |
| 9 | 96.0889 | 0.646 | air | asphere |
| 10 | -2.06473 | 0.35 | 1.634 / 23.8 | element 5, asphere |
| 11 | -3.5773 | 0.07 | air | asphere |
| 12 | 10.8864 | 1.152 | 1.535 / 56.3 | element 6, asphere |
| 13 | -1.70391 | 0.097 | air | asphere |
| 14 | 15.3846 | 0.923 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.33671 | 0.9 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.352553 | -1.85103E-03 | -3.40118E-03 | 7.83761E-03 | -1.1178E-02 | 7.494E-03 | -2.25623E-03 |
| 3 | -33.7368 | -4.12408E-02 | 4.54419E-02 | -2.38616E-02 | -2.36325E-03 | 7.59632E-03 | -3.29843E-03 |
| 4 | -9.47575 | -8.08093E-02 | 6.96078E-02 | -3.13092E-02 | 5.29695E-04 | 5.01418E-03 | -2.22181E-03 |
| 5 | -6.02858 | -4.19419E-02 | 3.07246E-02 | -1.31529E-02 | 2.75455E-03 | -1.11157E-03 | 2.12214E-04 |
| 6 | 3 | -9.49326E-03 | -1.02428E-02 | 1.38652E-03 | -1.05695E-03 | 0 | 0 |
| 7 | -0.6242 | -4.44571E-02 | 3.51367E-03 | -3.87828E-03 | -3.5995E-04 | 0 | 0 |
| 8 | -16.0325 | -2.44682E-02 | -1.31705E-02 | 3.00348E-03 | -6.35328E-04 | -4.41456E-04 | 1.91129E-04 |
| 9 | -20 | -1.02379E-02 | -2.07363E-02 | 3.71865E-03 | 2.26563E-04 | -4.60637E-05 | 5.60135E-05 |
| 10 | -1.50067 | 8.48765E-02 | -8.98396E-02 | 4.18718E-02 | -1.47834E-02 | 3.82222E-03 | -4.33119E-04 |
| 11 | -8.18413 | 2.22208E-02 | -3.01459E-02 | 1.25384E-02 | -3.88355E-03 | 8.20642E-04 | -6.93937E-05 |
| 12 | -15.5961 | -3.68193E-02 | 1.6394E-02 | -4.13324E-03 | 3.21097E-04 | 1.44523E-05 | -2.2388E-06 |
| 13 | -5.41368 | -2.752E-02 | 1.17221E-03 | 4.36791E-03 | -1.3405E-03 | 1.57879E-04 | -7.06951E-06 |
| 14 | -1 | -5.52252E-02 | 8.08138E-03 | -2.17936E-04 | -2.60573E-05 | -8.43969E-07 | 1.80932E-07 |
| 15 | -4.9951 | -2.04338E-02 | 3.00855E-03 | -3.06074E-04 | 1.95617E-05 | -7.52512E-07 | 1.29525E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.38 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.43 | mm | 0.123 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.51 | mm | 0.276 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.64 | mm | 0.0611 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
