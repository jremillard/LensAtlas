# Miniature camera lens, 5 elements, 4.48 mm, f/2.35

- lens: US9638894B2/embodiment-6
- source: US9638894B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 2.35
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.48 mm at f/2.35, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.695 | 0.776 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.142 | 0.045 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | 5.271 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.567 | 0.357 | air | asphere |
| 6 | 8.689 | 0.538 | 1.544 / 55.9 | element 3, asphere |
| 7 | -40.96 | 0.609 | air | asphere |
| 8 | 94.203 | 0.914 | 1.639 / 23.5 | element 4, asphere |
| 9 | 10.988 | 0.076 | air | asphere |
| 10 | 2.359 | 0.724 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.718 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.084239 | 4.4119E-03 | -2.2134E-02 | 6.4054E-02 | -9.2433E-02 | 6.3941E-02 | -1.8531E-02 | 0 |
| 2 | -90 | -1.3468E-01 | 2.6817E-01 | -3.4236E-01 | 3.0434E-01 | -1.9021E-01 | 5.5969E-02 | 0 |
| 4 | -62.7 | -2.0649E-01 | 4.4443E-01 | -5.2307E-01 | 4.8927E-01 | -3.8354E-01 | 1.6029E-01 | 0 |
| 5 | -12.25 | -5.2957E-02 | 2.4162E-01 | -2.2432E-01 | 1.6029E-01 | -1.1533E-01 | 5.9404E-02 | 0 |
| 6 | -1 | -7.7682E-02 | -1.6428E-02 | 1.18E-01 | -2.8951E-01 | 2.8995E-01 | -1.2062E-01 | 0 |
| 7 | 0 | -5.8847E-02 | -3.2213E-02 | 2.8062E-02 | -2.4243E-02 | -3.8925E-03 | 1.3387E-02 | -5.5571E-03 |
| 8 | -68.947 | 1.4269E-02 | -8.7209E-02 | 8.9279E-02 | -8.4269E-02 | 4.8303E-02 | -1.9065E-02 | 3.4001E-03 |
| 9 | -18.056 | -1.2976E-01 | 9.4054E-02 | -4.1256E-02 | 9.4862E-03 | -1.0772E-03 | 4.8186E-05 | 0 |
| 10 | -2.0379 | -3.0757E-01 | 1.3831E-01 | -3.0774E-02 | 3.7689E-03 | -2.4164E-04 | 6.2844E-06 | 4.7562E-10 |
| 11 | -1.0375 | -1.8962E-01 | 7.8151E-02 | -2.439E-02 | 4.9549E-03 | -5.9651E-04 | 3.8427E-05 | -1.0211E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.12 | mm | 0.065 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.22 | mm | 0.106 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.55 | mm | 0.156 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.53 | mm | 0.148 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
