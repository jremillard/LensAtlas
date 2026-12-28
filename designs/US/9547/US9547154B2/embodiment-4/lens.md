# Miniature camera lens, 4 elements, 2.344 mm, f/2.07

- lens: US9547154B2/embodiment-4
- source: US9547154B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.344
- f_number: 2.07
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.344 mm at
f/2.07, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.54478222 | 0.487 | 1.544 / 56.09 | element 1, asphere |
| 3 | 16.7930775 | 0.001 | air | asphere |
| 4 | infinity | 0.24 | air |  |
| 5 | 12.0808192 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 6 | 5.082491689 | 0.186 | air | asphere |
| 7 | -0.89540048 | 0.432 | 1.544 / 52.9 | element 3, asphere |
| 8 | -0.679833885 | 0.025 | air | asphere |
| 9 | 1.365501136 | 0.497 | 1.544 / 56.09 | element 4, asphere |
| 10 | 0.872742597 | 0.266 | air | asphere |
| 11 | infinity | 0.2 | 1.517 / 64.13 |  |
| 12 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.31429 | 4.737695E-01 | -1.039006E+00 | -1.297225E+00 | 1.306553E+01 | -3.028718E+01 | 1.800632E+01 | 0 |
| 3 | -0.00000267667 | -4.074658E-01 | 5.144696E-01 | -4.728974E+00 | 1.163796E+01 | -1.31964E+01 | 3.838551E+00 | 0 |
| 5 | -0.03678229 | -1.019036E+00 | 4.333086E+00 | -3.49976E+01 | 1.057741E+02 | -1.367989E+02 | 6.617539E+01 | 0 |
| 6 | -89.98956 | -3.726537E-01 | 2.020889E+00 | -9.038652E+00 | 1.733202E+01 | -1.528333E+01 | 5.116787E+00 | 0 |
| 7 | -0.11309 | 8.180921E-01 | -2.330334E+00 | 2.182057E+01 | -8.031341E+01 | 1.426075E+02 | -1.245757E+02 | 4.329677E+01 |
| 8 | -3.865357 | -8.631224E-01 | 1.636988E+00 | 5.831143E-01 | -1.396189E+01 | 4.769059E+01 | -8.343037E+01 | 8.312053E+01 |
| 9 | -0.1274781 | -5.256318E-01 | 5.968521E-01 | -1.021886E+00 | 1.431483E+00 | -1.581217E+00 | 1.282935E+00 | -6.792613E-01 |
| 10 | -4.365098 | -3.166917E-01 | 6.016502E-01 | -1.060367E+00 | 1.278886E+00 | -1.021661E+00 | 5.266889E-01 | -1.670045E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -4.494637E+01 | 1.023251E+01 |
| 9 | 2.030504E-01 | -2.576893E-02 |
| 10 | 2.944449E-02 | -2.201968E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3442 | mm | 0.00938 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.082 | mm | 0.0247 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.701 | mm | 0.11 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.025 | mm | 0.0242 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms.
- Surface 8 A14 is printed +83.43037; it is read as -83.43037, which reproduces the patent's
  inflection point HIF321 0.60353, SGI321 -0.24416. The second block of the coefficient table is
  headed 7 8 7 8 but is surfaces 7 to 10.
- **Doubtful value** `f_element2` (calculated -13.8205): element focal lengths are at the 555 nm
  reference wavelength, the indices are d-line (-13.701 printed, -13.82 calculated).
