# Miniature camera lens, 7 elements, 4.73 mm, f/2.2

- lens: US10502931B2/embodiment-4
- source: US10502931B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: 2.2
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.73 mm at f/2.2, with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.289 | 0.18 | 1.584 / 28.2 | element 1, asphere |
| 2 | -2.355 | 0.05 | air | asphere |
| 3 | 1.568 | 0.386 | 1.559 / 40.4 | element 2, asphere |
| 4 | 1.454 | 0.229 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 2.219 | 0.554 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.185 | 0.086 | air | asphere |
| 8 | 47.943 | 0.428 | 1.671 / 19.5 | element 4, asphere |
| 9 | 2.84 | 0.496 | air | asphere |
| 10 | -12.722 | 0.313 | 1.66 / 20.3 | element 5, asphere |
| 11 | -8.928 | 0.083 | air | asphere |
| 12 | -4.586 | 0.426 | 1.544 / 55.9 | element 6, asphere |
| 13 | -5.136 | 0.311 | air | asphere |
| 14 | 2.488 | 1.059 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.926 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.019 | -3.4876E-03 | -2.5505E-03 | 1.0135E-07 | 2.4879E-04 | 4.8583E-08 | 0 | 0 |
| 2 | -13.559 | -1.255E-03 | -3.2167E-03 | -3.5043E-04 | 4.021E-04 | -9.8993E-12 | -1.2959E-12 | 0 |
| 3 | -1.7352 | -5.2075E-02 | 1.7785E-02 | -1.4573E-02 | -7.9178E-04 | 0 | 0 | 0 |
| 4 | -1.4853 | -8.7886E-02 | -1.7861E-02 | -1.3546E-02 | 6.0961E-03 | 0 | 0 | 0 |
| 6 | -2.0022 | 3.7206E-02 | -6.5578E-02 | -1.4121E-02 | 1.5773E-02 | 0 | 0 | 0 |
| 7 | -84.126 | 5.354E-02 | -2.1318E-01 | 1.8797E-01 | -5.4489E-02 | 1.6948E-11 | 0 | 0 |
| 8 | -89.422 | 1.0812E-01 | -3.8882E-01 | 4.6502E-01 | -2.3175E-01 | 4.0732E-02 | 0 | 0 |
| 9 | 3.6279 | -3.6109E-02 | -8.9383E-02 | 1.236E-01 | -6.1046E-02 | 7.2715E-03 | 2.4886E-07 | 0 |
| 10 | 61.854 | -2.2273E-02 | -6.9329E-02 | 6.2979E-02 | 1.8181E-02 | -2.0705E-02 | 2.4865E-03 | 0 |
| 11 | 16.641 | -7.8625E-02 | 4.0575E-02 | -4.1545E-02 | 3.9301E-02 | -7.0796E-03 | -1.772E-03 | 0 |
| 12 | 7.0856 | -8.7559E-02 | 3.058E-01 | -2.6245E-01 | 1.1118E-01 | -2.0996E-02 | 1.2059E-03 | 0 |
| 13 | -5.5071 | -2.3596E-01 | 4.0198E-01 | -2.4592E-01 | 7.3425E-02 | -8.8333E-03 | 5.7505E-05 | 0 |
| 14 | -1.6867 | -3.1653E-01 | 2.5571E-01 | -1.4439E-01 | 5.3836E-02 | -1.2368E-02 | 1.5585E-03 | -8.1915E-05 |
| 15 | -4.3549 | -1.0636E-01 | 5.5241E-02 | -2.1178E-02 | 5.3443E-03 | -8.5437E-04 | 7.7978E-05 | -3.1254E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.0189 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22378.07 | mm | 179 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 166.5 | mm | 1.33 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 43.91 | mm | 0.351 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -108.49 | mm | 0.868 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -46.4 | mm | 0.371 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 25383.8): element is nearly afocal (f1 = 22378), the
  rounded radii cannot reproduce it better.
