# Infrared lens, 4 elements, 3.28 mm, f/1.37

- lens: US10302916B2/embodiment-7
- source: US10302916B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 1.37
- half_field_deg: 34.4
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.28 mm at f/1.37, with a half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.186 | air | stop |
| 2 | 2.695 | 0.848 | 1.536 / 55.9 | element 1, asphere |
| 3 | -34.563 | 0.154 | air | asphere |
| 4 | infinity | 0.285 | air |  |
| 5 | infinity | 0.29 | 1.647 / 19.5 | element 2, asphere |
| 6 | 163.655 | 0.605 | air | asphere |
| 7 | -0.813 | 0.447 | 1.597 / 26 | element 3, asphere |
| 8 | -1.054 | -0.587 | air | asphere |
| 9 | infinity | 0.667 | air |  |
| 10 | 1.445 | 0.961 | 1.647 / 19.5 | element 4, asphere |
| 11 | 1.848 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.51 / 64.2 |  |
| 13 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.9285 | 5.0934E-02 | -2.815E-02 | -1.2259E-02 | 1.6621E-02 | -8.0325E-03 | 0 | 0 |
| 3 | -61.655 | -1.9132E-02 | -5.6666E-02 | 2.6272E-02 | -8.3309E-03 | 7.2637E-04 | 0 | 0 |
| 5 | 0 | 6.6321E-02 | -3.2008E-01 | 3.5431E-01 | -2.9922E-01 | 1.3723E-01 | -2.2756E-02 | 0 |
| 6 | 2 | 1.1054E-01 | -2.0958E-01 | 9.5378E-02 | 5.6091E-02 | -1.1059E-01 | 5.6037E-02 | -9.2837E-03 |
| 7 | -0.98026 | 5.1378E-01 | -7.2344E-01 | 6.4565E-01 | -3.1461E-01 | 8.5811E-02 | -1.0776E-02 | 1.6441E-04 |
| 8 | -0.62196 | 1.8479E-01 | -3.4366E-01 | 5.5125E-01 | -5.5799E-01 | 3.3607E-01 | -1.0066E-01 | 1.1588E-02 |
| 10 | -1.5894 | -1.3994E-01 | 8.253E-02 | -3.1377E-02 | 5.986E-03 | -6.8703E-05 | -1.608E-04 | 1.7538E-05 |
| 11 | -0.72105 | -1.2883E-01 | 6.0888E-02 | -2.5676E-02 | 6.8007E-03 | -1.0003E-03 | 6.2093E-05 | -3.0544E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -253.01 | mm | 2.02 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.55 | mm | 0.156 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.28 | mm | 0.0422 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
