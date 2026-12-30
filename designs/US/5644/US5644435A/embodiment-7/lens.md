# Zoom projection lens, 9 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-7
- source: US5644435A
- example: Embodiment 7, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117
- f_number: 4.5
- half_field_deg: 24.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 9 elements with spherical surfaces only. The focal length
is 117 mm at f/4.5, with a half field of 24.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.95091 | 3.8 | 1.806 / 40.7 | element 1 |
| 2 | 46.71 | 6.54 | air |  |
| 3 | 76.17801 | 3.8 | 1.806 / 40.7 | element 2 |
| 4 | 63.1413 | 12.07 | air |  |
| 5 | -170.3138 | 3.8 | 1.713 / 53.9 | element 3 |
| 6 | 165.03217 | 0.3 | air |  |
| 7 | 81.14941 | 8 | 1.719396 / 28.49 | element 4 |
| 8 | -2447.83496 | 42.77 | air |  |
| 9 | 170.76007 | 6 | 1.650846 / 57.81 | element 5 |
| 10 | -341.42588 | 0.3 | air |  |
| 11 | 78.30954 | 5 | 1.550768 / 60.14 | element 6 |
| 12 | 251.11868 | 19.53 | air |  |
| 13 | infinity | 5.02 | air | stop |
| 14 | -67.60575 | 3.8 | 1.793252 / 30.22 | element 7 |
| 15 | 132.56695 | 5.9 | air |  |
| 16 | -139.05902 | 7.07 | 1.62 / 60.3 | element 8 |
| 17 | -76.64631 | 0.3 | air |  |
| 18 | 549.48221 | 8 | 1.675587 / 56.1 | element 9 |
| 19 | -66.20626 | 187.463038 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.5 | mm | 0.0585 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 187.463). The
  patent means something else, or the number was misread.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
