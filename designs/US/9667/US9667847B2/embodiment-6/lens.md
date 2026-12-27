# Miniature camera lens, 4 elements, 4.62 mm, f/2.45

- lens: US9667847B2/embodiment-6
- source: US9667847B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2.45
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 4.62 mm at f/2.45, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.217 | 0.823 | 1.528 / 55.7 | element 1, asphere |
| 2 | -2.589 | -0.094 | air | asphere |
| 3 | infinity | 0.144 | air | stop |
| 4 | -4.044 | 0.23 | 1.621 / 23.5 | element 2, asphere |
| 5 | 1.952 | 1.567 | air | asphere |
| 6 | -2.037 | 0.25 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.655 | 0.173 | air | asphere |
| 8 | -1.179 | 0.3 | 1.537 / 55.9 | element 4, asphere |
| 9 | -2.835 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.51 / 64.2 |  |
| 11 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.5682 | 1.557E-01 | 1.6252E-02 | -2.1589E-01 | 4.2254E-01 | -3.643E-01 | 7.304E-02 |
| 2 | -9.4488 | -1.1962E-02 | 1.5258E-01 | -1.5872E-01 | -2.7911E-01 | 4.6506E-01 | -1.916E-01 |
| 4 | -16.957 | -1.1701E-02 | 5.6359E-02 | 1.4459E+00 | -5.2508E+00 | 7.1494E+00 | -3.3942E+00 |
| 5 | 1.1619 | 6.6095E-02 | -4.9373E-01 | 5.5707E+00 | -1.947E+01 | 3.2232E+01 | -1.957E+01 |
| 6 | 0.32059 | -3.2273E-01 | -2.1129E-01 | 1.582E+00 | -6.9016E+00 | 9.9166E+00 | -4.2205E+00 |
| 7 | -18.009 | -2.2646E-01 | 1.1753E+00 | -4.3243E+00 | 6.1807E+00 | -4.2357E+00 | 1.2548E+00 |
| 8 | 0.0085164 | 1.2738E+00 | -1.5777E+00 | 4.8502E-01 | 8.6293E-01 | -9.0078E-01 | 2.8385E-01 |
| 9 | -1.1926 | 4.6532E-01 | -7.4545E-01 | 5.3366E-01 | -2.0739E-01 | 3.9E-02 | -2.3421E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.37 | mm | 0.091 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.729621). The patent means something else, or the number was misread.
