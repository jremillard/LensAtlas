# Miniature camera lens, 6 elements, 5.47 mm, f/2.55

- lens: US11137577B2/embodiment-4
- source: US11137577B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.47
- f_number: 2.55
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.47 mm at f/2.55, with a half field of 29 degrees.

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
- Half field: 29.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.479 | air | stop |
| 2 | 1.466 | 0.733 | 1.545 / 56.1 | element 1, asphere |
| 3 | 24.112 | 0.194 | air | asphere |
| 4 | -18.649 | 0.152 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.848 | 0.34 | air | asphere |
| 6 | infinity | 0.215 | air |  |
| 7 | -10.743 | 0.244 | 1.669 / 19.4 | element 3, asphere |
| 8 | -11.875 | 0.991 | air | asphere |
| 9 | 2.87 | 0.491 | 1.544 / 56 | element 4, asphere |
| 10 | 1.648 | 0.25 | air | asphere |
| 11 | 106.789 | 0.612 | 1.614 / 26 | element 5, asphere |
| 12 | -200 | 0.015 | air | asphere |
| 13 | 6.538 | 0.3 | 1.65 / 21.8 | element 6, asphere |
| 14 | 6.79 | 0.6 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24126 | 1.3258E-02 | -2.9121E-03 | 2.5008E-02 | -2.3198E-02 | 1.2768E-02 | 0 | 0 |
| 3 | 56.022 | -4.4611E-03 | 6.4611E-02 | -8.5595E-02 | 8.5103E-02 | -3.6183E-02 | 0 | 0 |
| 4 | -99 | -1.1545E-02 | 2.4946E-01 | -3.4494E-01 | 2.8297E-01 | -1.2639E-01 | 0 | 0 |
| 5 | -30.914 | 6.2698E-02 | 2.7743E-01 | -5.0372E-01 | 7.9774E-01 | -6.6246E-01 | 2.2324E-01 | 0 |
| 7 | -36.678 | -1.9236E-01 | 1.8888E-01 | -5.526E-02 | 1.8117E-01 | -1.7346E-01 | 3.652E-02 | 0 |
| 8 | -79.353 | -1.7528E-01 | 2.048E-01 | -1.0281E-01 | 1.4574E-01 | -7.2302E-02 | 0 | 0 |
| 9 | -0.84337 | -2.3419E-01 | 8.4042E-02 | -1.0231E-01 | 1.0412E-01 | -5.2007E-02 | 1.2596E-02 | -1.185E-03 |
| 10 | -8.1926 | -7.1472E-02 | -3.6796E-02 | 5.5512E-02 | -2.8835E-02 | 7.5313E-03 | -9.369E-04 | 2.8379E-05 |
| 11 | -99 | -7.9946E-02 | 8.8904E-02 | -4.0551E-02 | 8.1368E-03 | -3.2585E-04 | -1.4252E-04 | 2.332E-05 |
| 12 | 90 | 1.4504E-02 | -3.9888E-03 | -1.8634E-03 | 3.2944E-04 | 4.4562E-05 | -1.0922E-05 | 5.0541E-07 |
| 13 | -1.2346 | 1.2288E-03 | -2.3074E-03 | 8.9291E-04 | -1.5666E-04 | 1.2315E-05 | -3.7321E-07 | 0 |
| 14 | -6.0996 | -7.4329E-02 | 3.9729E-02 | -8.9605E-03 | 1.0542E-03 | -6.4308E-05 | 1.61E-06 | 0 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 2.6135E-06 |
| 11 | -1.1152E-06 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.47 | mm | 0.0219 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -184.35 | mm | 1.47 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.28 | mm | 0.0662 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 113.52 | mm | 0.908 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 184.6 | mm | 1.48 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
