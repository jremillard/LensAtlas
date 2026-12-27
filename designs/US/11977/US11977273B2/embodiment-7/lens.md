# Miniature camera lens, 3 elements, 1.35 mm, f/2.1

- lens: US11977273B2/embodiment-7
- source: US11977273B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens system and photographing module". It has 3
elements and 6 aspheric surfaces. The focal length is 1.35 mm at f/2.1, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.054 | air | stop |
| 2 | 0.812 | 0.24 | 1.544 / 56 | element 1, asphere |
| 3 | 7.354 | 0.255 | air | asphere |
| 4 | -0.734 | 0.34 | 1.544 / 56 | element 2, asphere |
| 5 | -0.394 | 0.021 | air | asphere |
| 6 | 1.025 | 0.21 | 1.642 / 22.5 | element 3, asphere |
| 7 | 0.432 | 0.201 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1393 | -7.3926E-01 | 1.8625E+01 | -2.2619E+02 | 7.4916E+02 | 5.3269E+03 | -3.2677E+04 | 1.5279E+04 |
| 3 | -0.6103 | 3.7318E-01 | -1.2873E+01 | 2.0059E+02 | -1.5104E+03 | 7.4356E+03 | -3.5126E+03 | -8.2314E+04 |
| 4 | 0.22647 | 1.3237E+00 | -3.6706E+01 | 3.4957E+02 | -1.8986E+03 | 1.0237E+04 | -2.7348E+04 | 1.1181E+04 |
| 5 | -3.2676 | -2.6809E+00 | 3.9478E+00 | -1.8309E+00 | -7.1354E+00 | 3.946E+02 | -6.175E+02 | 2.3095E+02 |
| 6 | -3.8347 | -3.4322E+00 | 7.1935E+00 | -5.4098E+00 | 1.1498E+01 | -7.0522E+01 | -1.9064E+01 | -5.6151E+01 |
| 7 | -5.3534 | -1.8281E+00 | 4.4218E+00 | -5.1237E+00 | -2.932E+00 | 1.1543E+01 | -9.4739E+00 | 2.0518E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.18 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.904802). The patent means something else, or the number was misread.
