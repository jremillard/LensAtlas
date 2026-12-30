# Zoom lens, 18 elements, 72.1 mm

- lens: US12449644B2/table-4
- source: US12449644B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: not given
- half_field_deg: 16.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements with spherical surfaces only. The
focal length is 72.1 mm, with a half field of 16.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 16.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.0842 | 5.95 | 1.4875 / 70.32 | element 1 |
| 2 | 264.5438 | 0.1 | air |  |
| 3 | 76.9959 | 1 | 1.62 / 36.4 | element 2 |
| 4 | 48.0525 | 8.95 | 1.497 / 81.64 | element 3 |
| 5 | 237.001 | 2 | air |  |
| 6 | 212.5326 | 1 | 1.9537 / 32.32 | element 4 |
| 7 | 35.1692 | 2.15 | air |  |
| 8 | 52.5161 | 1 | 1.5935 / 67 | element 5 |
| 9 | 25.5276 | 6.4 | 1.963 / 24.11 | element 6 |
| 10 | 56.3526 | 4.91 | air |  |
| 11 | -81.6868 | 1 | 1.755 / 52.32 | element 7 |
| 12 | 117.0223 | 22.209 | air |  |
| 13 | 229.9072 | 3.32 | 2.0007 / 25.46 | element 8 |
| 14 | -149.7696 | 19.979 | air |  |
| 15 | 108.7396 | 4.23 | 1.5186 / 69.89 | element 9 |
| 16 | -81.0701 | 0.1 | air |  |
| 17 | 44.1054 | 6.79 | 1.4971 / 81.56 | element 10 |
| 18 | -43.2444 | 1 | 1.9229 / 20.88 | element 11 |
| 19 | 208.7919 | 6.96 | air |  |
| 20 | infinity | 8.931 | air | stop |
| 21 | -123.9327 | 2.46 | 2.0027 / 19.32 | element 12 |
| 22 | -59.8965 | 0.1 | air |  |
| 23 | 76.0756 | 2.78 | 1.4971 / 81.56 | element 13 |
| 24 | -9120.5459 | 2.155 | air |  |
| 25 | -400.9124 | 3.38 | 1.7847 / 25.64 | element 14 |
| 26 | -35.1385 | 1 | 1.744 / 44.9 | element 15 |
| 27 | 31.1285 | 4.073 | air |  |
| 28 | 86.5286 | 1 | 1.8513 / 40.1 | element 16 |
| 29 | 46.8866 | 3.27 | air |  |
| 30 | 51.7194 | 5.85 | 1.6976 / 55.51 | element 17 |
| 31 | -51.0112 | 17.106 | air |  |
| 32 | -83.2716 | 1 | 1.7296 / 54.07 | element 18 |
| 33 | 200 | 35.348 | air |  |
| 34 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | lens table of Table 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 37.81 | mm | 0.151 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 37.9616). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 14, 20, 24, 27, 31, 33 of the patent is variable. The lens is given
  at one setting only, the first that the patent prints.
