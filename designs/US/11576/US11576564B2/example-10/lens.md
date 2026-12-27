# Camera lens, 6 elements, 1 mm, f/2.98

- lens: US11576564B2/example-10
- source: US11576564B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.98
- half_field_deg: 40.25
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.98, with a half field
of 40.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 23.2251 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2505 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5806 | 1.88815 / 40.76 | element 1 |
| 2 | 1.5793 | 2.0327 | air |  |
| 3 | -4.2228 | 1.7187 | 1.97189 / 17.47 | element 2 |
| 4 | -4.2228 | 0.3484 | air |  |
| 5 | infinity | 0.929 | 1.49557 / 75 |  |
| 6 | infinity | 0.0697 | air |  |
| 7 | infinity | 0.4767 | air | stop |
| 8 | -46.96 | 1.8116 | 1.88815 / 40.76 | element 3 |
| 9 | -4.7495 | 0.902 | air |  |
| 10 | 6.2735 | 1.5793 | 1.75844 / 52.32 | element 4 |
| 11 | -3.3749 | 0.6968 | 1.97189 / 17.47 | element 5 |
| 12 | -68.3554 | 0.588 | air |  |
| 13 | 3.3625 | 2.9031 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.0232 | 1.515 / 64 |  |
| 15 | infinity | 0.8129 | 1.507 / 63.26 |  |
| 16 | infinity | 0.001389 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.2505 deg | 0.996 | mm | 0.0199 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.64824). The patent means something else, or the number was misread.
