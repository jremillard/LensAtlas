# Wide-angle lens, 6 elements, 3.19 mm, f/2.08

- lens: US9103962B2/embodiment-4
- source: US9103962B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.08
- half_field_deg: 46.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 8 aspheric surfaces. The focal length is 3.19 mm at f/2.08, with a half field
of 46.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.604 | 0.8 | 1.487 / 70.4 | element 1 |
| 2 | 3.437 | 2.906 | air |  |
| 3 | -1.372 | 0.53 | 1.535 / 56.3 | element 2, asphere |
| 4 | -2.098 | 0.2 | air | asphere |
| 5 | 2.467 | 1.048 | 1.535 / 56.3 | element 3, asphere |
| 6 | -84.446 | 0.897 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 11.55 | 2.623 | 1.62 / 60.3 | element 4 |
| 9 | -3.175 | 0.479 | air |  |
| 10 | -0.759 | 0.464 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.624 | 0.1 | air | asphere |
| 12 | 2.476 | 1.742 | 1.535 / 56.3 | element 6, asphere |
| 13 | -6.757 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.9798 | -1.7353E-02 | -1.37E-03 | 2.5775E-03 | -6.3828E-04 | 6.9855E-05 | -3.4519E-06 | 5.9178E-08 |
| 4 | -9.0884 | -5.3942E-02 | 1.9618E-02 | -4.8198E-03 | 1.0497E-03 | -1.6239E-04 | 1.3661E-05 | -4.4464E-07 |
| 5 | -4.3425 | -8.5344E-03 | -1.5075E-02 | 1.8183E-02 | -9.3997E-03 | 2.9308E-03 | -5.1766E-04 | 3.8897E-05 |
| 6 | 17.081 | -7.9297E-03 | -1.0683E-02 | 1.1762E-02 | -5.7196E-03 | 1.8102E-03 | -3.7071E-04 | 3.56E-05 |
| 10 | -2.5779 | -3.1703E-03 | 3.3446E-02 | -4.0078E-02 | 3.068E-02 | -1.3607E-02 | 3.0815E-03 | -2.7847E-04 |
| 11 | -7.277 | 5.3747E-03 | 2.6046E-02 | -1.9346E-02 | 9.2876E-03 | -2.4705E-03 | 3.1136E-04 | -1.3615E-05 |
| 12 | -10.359 | -2.3354E-02 | 1.4899E-02 | -6.1319E-03 | 1.7108E-03 | -2.8343E-04 | 2.5469E-05 | -9.7059E-07 |
| 13 | -1.903 | -1.4206E-03 | 3.7708E-03 | -2.0774E-03 | 6.4042E-04 | -1.178E-04 | 1.2457E-05 | -5.6402E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.59 | mm | 0.0687 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.94 | mm | 0.0795 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.31 | mm | 0.0345 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
