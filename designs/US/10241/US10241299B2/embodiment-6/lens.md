# Miniature camera lens, 4 elements, 1.322 mm, f/2.05

- lens: US10241299B2/embodiment-6
- source: US10241299B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.322
- f_number: 2.05
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.322 mm at
f/2.05, with a half field of 37.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.910134564 | 0.297 | 1.535 / 56.05 | element 1, stop, asphere |
| 2 | -2.234704553 | 0.146 | air | asphere |
| 3 | -0.911923961 | 0.264 | 1.535 / 56.05 | element 2, asphere |
| 4 | -0.494882008 | 0.068 | air | asphere |
| 5 | -0.316713012 | 0.181 | 1.636 / 23.89 | element 3, asphere |
| 6 | -0.449582937 | 0.03 | air | asphere |
| 7 | 0.470694691 | 0.211 | 1.544 / 56.09 | element 4, asphere |
| 8 | 0.314038592 | 0.123 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.266469 | -5.130804E-01 | -4.017185E+00 | 1.601752E+02 | -3.980061E+03 | 4.457354E+04 | -2.631628E+05 | 6.368479E+05 |
| 2 | 24.95254 | -8.945288E-01 | -1.875099E+00 | -1.180297E+02 | 2.709061E+03 | -2.206555E+04 | 6.78204E+04 | -2.84272E+04 |
| 3 | 2.717976 | -1.39824E+00 | 2.428942E+01 | -6.215338E+02 | 1.051518E+04 | -8.289563E+04 | 3.17433E+05 | -4.659187E+05 |
| 4 | -4.008969 | -1.221317E+00 | -3.420122E+01 | 6.420384E+02 | -5.621817E+03 | 3.089865E+04 | -1.025962E+05 | 1.522332E+05 |
| 5 | -6.300607 | -4.227344E+00 | 3.547631E+01 | -1.183421E+02 | -1.606236E+01 | 6.402369E+02 | -1.041974E+03 | 1.119349E+03 |
| 6 | -1.057859 | 2.969829E+00 | -1.556892E+01 | 1.260285E+02 | -5.044403E+02 | 2.609659E+02 | 3.703562E+03 | -6.938851E+03 |
| 7 | -9.87546 | -4.061699E+00 | 1.986941E+01 | -6.432516E+01 | 4.734763E+01 | 4.385064E+02 | -1.672881E+03 | 1.869852E+03 |
| 8 | -4.690981 | -2.447153E+00 | 1.109978E+01 | -3.827027E+01 | 8.621683E+01 | -1.24044E+02 | 1.00803E+02 | -3.577061E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3219 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
