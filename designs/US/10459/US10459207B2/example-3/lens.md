# Zoom lens, 19 elements, 72 to 390 mm, f/4.52 to 5.78

- lens: US10459207B2/example-3
- source: US10459207B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 390
- f_number: 4.52 to 5.78
- half_field_deg: 17 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus, and
manufacturing method for the zooming optical system". It has 19 elements with spherical surfaces
only. The focal length is 72 to 390 mm at f/4.52 to 5.78, with a half field of 17 to 3.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.52 | 17 | 2 | 25.107 | 6.466 | 29.312 | 32.947 | 62.005803 |
| 2 | 200 | 5.34 | 6.05 | 48.459 | 13.069 | 18.504 | 12.12 | 32.202 | 79.938226 |
| 3 | 390 | 5.78 | 3.1 | 67 | 2 | 29.573 | 2.428 | 30.353 | 91.472969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 235.129 | 2 | 1.883 / 40.7 | element 1 |
| 2 | 85.937 | 10.435 | 1.49782 / 82.6 | element 2 |
| 3 | -492.987 | 0.1 | air |  |
| 4 | 81.734 | 9.789 | 1.49782 / 82.6 | element 3 |
| 5 | -2477.191 | d5 | air |  |
| 6 | 94.48 | 3.279 | 1.79504 / 28.7 | element 4 |
| 7 | -1045.056 | 2 | 1.59319 / 67.9 | element 5 |
| 8 | 57.468 | 3.373 | air |  |
| 9 | -137.861 | 3.251 | 1.79504 / 28.7 | element 6 |
| 10 | -48.07 | 2 | 1.59319 / 67.9 | element 7 |
| 11 | 69.776 | 3.889 | air |  |
| 12 | -56.313 | 1.8 | 1.7725 / 49.6 | element 8 |
| 13 | 135.256 | d13 | air |  |
| 14 | 220.803 | 5.1 | 1.59319 / 67.9 | element 9 |
| 15 | -51.295 | 0.1 | air |  |
| 16 | 48.045 | 5.38 | 1.59319 / 67.9 | element 10 |
| 17 | -156.768 | 2 | 1.90366 / 31.3 | element 11 |
| 18 | 209.257 | d18 | air |  |
| 19 | -51.77 | 1.5 | 1.72916 / 54.6 | element 12 |
| 20 | 41.489 | 3.613 | 1.801 / 34.9 | element 13 |
| 21 | 331.492 | d21 | air |  |
| 22 | infinity | 2 | air | stop |
| 23 | 86.564 | 2 | 1.883 / 40.7 | element 14 |
| 24 | 47.702 | 5.771 | 1.51742 / 52.2 | element 15 |
| 25 | -52.61 | 0.1 | air |  |
| 26 | 60.874 | 4.753 | 1.49782 / 82.6 | element 16 |
| 27 | -65.98 | 2 | 1.84666 / 23.8 | element 17 |
| 28 | -423.943 | d28 | air |  |
| 29 | 43.795 | 3.743 | 1.7552 / 27.6 | element 18 |
| 30 | -80.63 | 1.5 | 1.883 / 40.7 | element 19 |
| 31 | 36.787 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.1 | mm | 0.22 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 17.0 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73 | mm | 0.292 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.5 | mm | 0.338 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 62.0058),
  `bf_2` (calculated 79.9382), `bf_3` (calculated 91.473). The patent means something else, or the
  number was misread.
