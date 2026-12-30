# Wide-angle lens, 4 elements, 1 mm, f/3.7

- lens: US10642005B2/example-11
- source: US10642005B2
- example: Example 11, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.7
- half_field_deg: 82.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/3.7, with a half field of 82.7 degrees.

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
| 1 | 10.167 | 0.35 | 1.5311 / 56 | element 1 |
| 2 | 1.555 | 0.99 | air |  |
| 3 | -6.566 | 0.35 | 1.5311 / 56 | element 2, asphere |
| 4 | 1.8 | 0.44 | air | asphere |
| 5 | 1.238 | 0.71 | 1.585 / 30 | element 3, asphere |
| 6 | -1.087 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air |  |
| 8 | infinity | 0.49 | air |  |
| 9 | 17.298 | 0.86 | 1.5311 / 56 | element 4, asphere |
| 10 | -10.313 | 0.67 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.26049E-02 | -1.73396E-04 | -1.79759E-03 |
| 4 | 0 | -5.56346E-02 | 4.39405E-01 | -6.297E-02 |
| 5 | 0 | -4.47881E-01 | -7.40999E-02 | -7.23506E-02 |
| 6 | 0 | -6.69872E-02 | -6.50344E-02 | -1.07138E-02 |
| 9 | 0 | -3.76689E-01 | -3.75298E-01 | -1.8281E-01 |
| 10 | 0 | 5.36738E-02 | -3.7772E-01 | 7.09463E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.67 | mm | 0.006 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.616039). The
  patent means something else, or the number was misread.
