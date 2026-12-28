# Infrared lens, 4 elements, 2.41 mm, f/1.53

- lens: US10634873B2/embodiment-11
- source: US10634873B2
- example: Embodiment 11, TABLE-US-00039 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.41
- f_number: 1.53
- half_field_deg: 42.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 2.41 mm at f/1.53, with a half field of 42.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.257 | air | stop |
| 2 | 1.317 | 0.513 | 1.634 / 20.4 | element 1, asphere |
| 3 | 2.778 | 0.362 | air | asphere |
| 4 | -28.731 | 0.299 | 1.634 / 20.4 | element 2, asphere |
| 5 | -5.946 | 0.243 | air | asphere |
| 6 | -1.02 | 0.487 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.791 | 0.03 | air | asphere |
| 8 | 1.381 | 0.405 | 1.634 / 20.4 | element 4, asphere |
| 9 | 0.82 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.508 / 64.2 |  |
| 11 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0753 | 5.4959E-02 | 1.0492E-01 | -1.9484E-01 | -2.6211E-01 | 1.2488E+00 | -1.1864E+00 | 0 |
| 3 | 9.7802 | -3.963E-02 | -4.5565E-01 | 1.0801E+00 | -1.3355E+00 | -4.6404E+00 | 1.1437E+01 | -7.6701E+00 |
| 4 | 63.171 | -3.6536E-01 | 5.7047E-01 | -7.7681E+00 | 3.6161E+01 | -1.0187E+02 | 1.4684E+02 | -7.9522E+01 |
| 5 | 3.7325 | -1.9598E-01 | -5.6492E-01 | 1.0803E+00 | -2.0683E+00 | 2.6479E+00 | 5.8189E-01 | -1.211E+00 |
| 6 | 0.11229 | 3.32E-01 | -1.0344E+00 | 7.8602E-01 | 3.5442E+00 | -3.5166E+00 | -2.0857E+00 | 2.6553E+00 |
| 7 | -6.3936 | -1.0902E+00 | 3.3258E+00 | -8.3756E+00 | 1.3896E+01 | -1.2822E+01 | 6.0361E+00 | -1.1414E+00 |
| 8 | -0.70024 | -5.8244E-01 | 5.5162E-01 | -3.7434E-01 | 1.6127E-01 | -4.1668E-02 | 5.9602E-03 | -3.6815E-04 |
| 9 | -5.1268 | -2.4265E-01 | 2.1541E-01 | -1.4747E-01 | 6.6425E-02 | -1.9002E-02 | 3.0844E-03 | -2.113E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00039 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.77 | mm | 0.0942 | printed | TABLE-US-00039 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00039 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
