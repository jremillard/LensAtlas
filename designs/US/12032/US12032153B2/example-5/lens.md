# Endoscope objective, 6 elements, 1 mm, f/3.06

- lens: US12032153B2/example-5
- source: US12032153B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.06
- half_field_deg: 40.05
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system
and endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.06,
with a half field of 40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3816 | 1.88815 / 40.76 | element 1 |
| 2 | 1.2607 | 1.3172 | air |  |
| 3 | -8.3502 | 0.8333 | 1.83932 / 37.16 | element 2 |
| 4 | -3.7874 | 0.7949 | air |  |
| 5 | infinity | 1.1423 | 1.88815 / 40.76 | element 3 |
| 6 | -3.2268 | 0.0795 | air |  |
| 7 | infinity | 0.0477 | air | stop |
| 8 | infinity | 0.6359 | 1.49557 / 75 |  |
| 9 | infinity | 0.5873 | air |  |
| 10 | 5.4054 | 1.3514 | 1.88815 / 40.76 | element 4 |
| 11 | -1.5808 | 0.4769 | 1.97189 / 17.47 | element 5 |
| 12 | -8.5141 | 0.5984 | air |  |
| 13 | 5.5644 | 0.9539 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.0318 | air |  |
| 15 | infinity | 0.7949 | 1.6135 / 50.49 |  |
| 16 | infinity | -0.032039 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 40.05 deg | 1.037 | mm | 0.0207 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.655605). The
  patent means something else, or the number was misread.
