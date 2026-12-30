# Wide-angle lens, 4 elements, 1 mm, f/4.5

- lens: US10642005B2/example-6
- source: US10642005B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 82.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/4.5, with a half field of 82.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.015 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.13 | 0.34 | 1.5311 / 56 | element 1 |
| 2 | 1.355 | 0.84 | air |  |
| 3 | 8.564 | 0.34 | 1.5311 / 56 | element 2, asphere |
| 4 | 0.805 | 0.3 | air | asphere |
| 5 | 0.97 | 0.71 | 1.585 / 30 | element 3, asphere |
| 6 | -1.246 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air |  |
| 8 | infinity | 0.63 | air |  |
| 9 | 2.434 | 0.9 | 1.5311 / 56 | element 4, asphere |
| 10 | -16.677 | 0.79 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.43833E-02 | -1.05006E-01 | -2.6716E-03 |
| 4 | 0 | -3.15336E-01 | -1.10611E-01 | -2.3869E-02 |
| 5 | -2.059 | -1.10973E-01 | -2.07461E-01 | -6.7923E-03 |
| 6 | 0 | -1.47047E-02 | -3.8631E-02 | 1.42218E-04 |
| 9 | 0 | -3.43961E-01 | 8.65281E-03 | -3.03525E-03 |
| 10 | 0 | -1.56693E-02 | -1.82646E-01 | -3.20979E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.79 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.729612). The
  patent means something else, or the number was misread.
