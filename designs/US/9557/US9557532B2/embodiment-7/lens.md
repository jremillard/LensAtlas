# Miniature camera lens, 6 elements, 4.79 mm, f/2.15

- lens: US9557532B2/embodiment-7
- source: US9557532B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.79
- f_number: 2.15
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.79 mm at f/2.15, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop |
| 2 | 2.208 | 0.468 | 1.535 / 56.3 | element 1, asphere |
| 3 | 7.625 | 0.069 | air | asphere |
| 4 | 2.56 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.736 | 0.273 | air | asphere |
| 6 | 4.643 | 0.57 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.32 | 0.248 | air | asphere |
| 8 | 3.85 | 0.368 | 1.544 / 55.9 | element 4, asphere |
| 9 | 31.07 | 0.673 | air | asphere |
| 10 | -1.166 | 0.367 | 1.614 / 25.6 | element 5, asphere |
| 11 | -1.423 | 0.03 | air | asphere |
| 12 | 2.549 | 1.202 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.98 | 0.8 | air | asphere |
| 14 | infinity | 0.28 | 1.517 / 64.2 |  |
| 15 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1535 | 1.5803E-03 | -6.7466E-03 | -2.2964E-03 | -3.9256E-03 | 5.5522E-03 | -2.1967E-03 | 0 |
| 3 | -90 | -4.186E-02 | 3.3679E-02 | -1.6783E-02 | 1.0731E-03 | 2.8359E-03 | -7.3836E-04 | 0 |
| 4 | -16.047 | -4.062E-02 | 1.8878E-02 | 8.3696E-03 | -6.2242E-03 | 1.6201E-03 | 8.5628E-05 | 0 |
| 5 | -4.899 | 3.2028E-03 | 8.7378E-03 | 1.5782E-02 | -1.6039E-02 | 5.0304E-03 | -3.4298E-04 | 0 |
| 6 | -22.49 | 1.4096E-02 | 9.9094E-04 | 1.036E-03 | -4.2467E-04 | -1.4073E-04 | 0 | 0 |
| 7 | -55.895 | -4.3951E-02 | 3.801E-03 | 1.781E-03 | -5.0986E-03 | 8.9205E-04 | 0 | 0 |
| 8 | -3.9384 | -5.2839E-02 | -3.3287E-03 | -8.6064E-04 | -5.8865E-03 | 8.3359E-04 | 1.3074E-03 | -7.4555E-04 |
| 9 | 20 | -1.395E-02 | -1.1583E-02 | -4.5097E-04 | 8.3765E-04 | -2.6E-04 | 1.0683E-04 | 0 |
| 10 | -3.7644 | -1.7834E-02 | -9.8058E-03 | 1.1222E-02 | -2.8526E-03 | 2.114E-04 | 8.172E-05 | -5.5907E-05 |
| 11 | -0.80324 | 5.1101E-02 | -6.8961E-03 | 3.5678E-03 | 5.7303E-04 | -1.9845E-04 | -8.156E-05 | 1.6416E-05 |
| 12 | -16.625 | -6.9539E-02 | 2.097E-02 | -8.0047E-03 | 2.5886E-03 | -4.513E-04 | 3.8468E-05 | -1.2843E-06 |
| 13 | -5.624 | -3.2627E-02 | 7.3856E-03 | -1.7413E-03 | 2.9843E-04 | -3.3194E-05 | 2.0762E-06 | -5.4614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.79 | mm | 0.0192 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.64 | mm | 0.0451 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.61 | mm | 0.0769 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.71 | mm | 0.174 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.04 | mm | 0.0643 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.09 | mm | 0.185 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -62.97 | mm | 0.504 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
