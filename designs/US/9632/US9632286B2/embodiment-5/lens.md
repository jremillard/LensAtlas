# Miniature camera lens, 4 elements, 2.325 mm, f/2.2

- lens: US9632286B2/embodiment-5
- source: US9632286B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.325
- f_number: 2.2
- half_field_deg: 44.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.325 mm at
f/2.2, with a half field of 44.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0214 | air | stop |
| 2 | 1.67084 | 0.44308 | 1.544 / 56.09 | element 1, asphere |
| 3 | -21.58531 | 0.28278 | air | asphere |
| 4 | 24.06972 | 0.18 | 1.642 / 22.46 | element 2, asphere |
| 5 | 7.38982 | 0.14956 | air | asphere |
| 6 | -0.92975 | 0.43291 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.75964 | 0.04596 | air | asphere |
| 8 | 1.38293 | 0.57352 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.90752 | 0.27054 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.1115 | 4.241619E-01 | -9.931369E-01 | -3.155556E+00 | 1.819523E+01 | -2.916756E+01 | 0 | 0 |
| 3 | -0.00000000000897 | -5.072498E-01 | 1.449952E+00 | -1.140515E+01 | 3.723216E+01 | -5.399625E+01 | 2.453947E+01 | 0 |
| 4 | 0 | -9.982605E-01 | 3.05933E+00 | -3.295404E+01 | 1.320933E+02 | -2.089202E+02 | 1.165926E+02 | 0 |
| 5 | -0.191248 | -3.949005E-01 | 3.194517E+00 | -1.979587E+01 | 5.053033E+01 | -5.48001E+01 | 2.135825E+01 | 0 |
| 6 | -0.004292494 | 9.883008E-01 | 3.519829E+00 | -1.942998E+01 | 3.835298E+01 | -3.437227E+01 | 1.222138E+01 | 0 |
| 7 | -4.483884 | -5.760551E-01 | 2.444129E+00 | -1.253424E+01 | 5.190505E+01 | -1.369031E+02 | 2.28543E+02 | -2.374043E+02 |
| 8 | 0 | -1.684271E-01 | -1.614884E+00 | 4.595513E+00 | -6.918888E+00 | 5.736184E+00 | -2.081947E+00 | -3.279818E-01 |
| 9 | -2.434696 | -3.714594E-01 | 2.693021E-01 | -6.317155E-02 | -1.047034E-01 | 1.157767E-01 | -5.269062E-02 | 1.170667E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.409133E+02 | -3.635935E+01 |
| 8 | 5.082399E-01 | -1.152344E-01 |
| 9 | -1.044706E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.325 | mm | 0.0093 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.536 | mm | 0.132 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.006 | mm | 0.032 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.425 | mm | 0.0674 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -16.6806): patent's f2 is at the 555 nm reference
  wavelength, indices are d-line.
