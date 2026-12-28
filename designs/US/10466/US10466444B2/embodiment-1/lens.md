# Miniature camera lens, 6 elements, 6.36 mm, f/2.25

- lens: US10466444B2/embodiment-1
- source: US10466444B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.36
- f_number: 2.25
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.36 mm at f/2.25, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.064 | 1.235 | 1.545 / 56.1 | element 1, asphere |
| 2 | -7.465 | 0.06 | air | asphere |
| 3 | -30.55 | 0.22 | 1.584 / 28.2 | element 2, asphere |
| 4 | 4.829 | 0.06 | air | asphere |
| 5 | 4.561 | 0.447 | 1.544 / 56 | element 3, asphere |
| 6 | 4.722 | 0.085 | air | asphere |
| 7 | infinity | 0.152 | air | stop |
| 8 | 6.554 | 0.614 | 1.614 / 26 | element 4, asphere |
| 9 | 2.287 | 1.067 | air | asphere |
| 10 | -17.955 | 0.308 | 1.544 / 56 | element 5, asphere |
| 11 | infinity | 0.064 | air | asphere |
| 12 | -100 | 0.561 | 1.681 / 18.6 | element 6, asphere |
| 13 | -20.846 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.909 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10409 | -2.7106E-03 | -5.3834E-04 | 4.8224E-04 | -9.6809E-05 | -6.349E-05 | 0 | 0 |
| 2 | -60.723 | -1.1871E-01 | 3.0883E-01 | -2.4013E-01 | 8.1255E-02 | -1.0084E-02 | 0 | 0 |
| 3 | -18.424 | -2.3143E-01 | 5.3156E-01 | -4.0857E-01 | 1.3651E-01 | -1.5699E-02 | 0 | 0 |
| 4 | 0.75269 | -4.4389E-02 | -2.7032E-02 | 3.7249E-01 | -3.779E-01 | 1.1231E-01 | 0 | 0 |
| 5 | 12.693 | 1.1556E-01 | -2.5899E-01 | 4.6339E-01 | -3.1265E-01 | 6.421E-02 | 0 | 0 |
| 6 | -99 | 2.9863E-02 | -5.4703E-02 | 1.5282E-02 | 7.7034E-02 | -6.2498E-02 | 0 | 0 |
| 8 | 42.997 | -2.1555E-01 | 1.4332E-01 | -6.2372E-02 | -1.5647E-01 | 2.9304E-01 | -1.7693E-01 | 0 |
| 9 | 3.4318 | -1.2324E-01 | 1.0875E-01 | -2.5967E-02 | -1.0241E-01 | 1.8598E-01 | -9.3295E-02 | 0 |
| 10 | -90.284 | -9.5941E-02 | -1.1158E-01 | -3.5643E-02 | 3.4539E-01 | -4.6441E-01 | 2.6214E-01 | -5.2662E-02 |
| 11 | 0 | 3.6536E-01 | -1.1663E+00 | 1.3808E+00 | -8.983E-01 | 3.1516E-01 | -5.3286E-02 | 3.1257E-03 |
| 12 | 90 | 3.3023E-01 | -8.4278E-01 | 9.728E-01 | -6.2756E-01 | 2.2898E-01 | -4.4208E-02 | 3.5189E-03 |
| 13 | -56.39 | -8.1561E-03 | -5.953E-02 | 5.5036E-02 | -2.1988E-02 | 3.0287E-03 | 1.914E-04 | -5.6412E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.36 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 124.3 | mm | 0.994 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -33 | mm | 0.264 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 38.56 | mm | 0.308 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
