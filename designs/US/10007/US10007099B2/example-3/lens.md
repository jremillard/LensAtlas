# Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.6 to 5.5

- lens: US10007099B2/example-3
- source: US10007099B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.26 to 99.05
- f_number: 3.6 to 5.5
- half_field_deg: 37.19 to 6.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length
is 14.26 to 99.05 mm at f/3.6 to 5.5, with a half field of 37.19 to 6.23 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.26 | 3.6 | 37.185 | 2.301 | 26.501 | 2.392 | 3.53 | 13.5 | 1.116676 |
| 2 | 37.58 | 5 | 16.056 | 13.711 | 8.831 | 3.802 | 8.133 | 17.703 | 1.16911 |
| 3 | 99.05 | 5.5 | 6.231 | 30.225 | 2.045 | 14.447 | 2 | 13.5 | 0.938915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.637 | 1.2 | 1.8467 / 23.78 | element 1 |
| 2 | 35.997 | 5.169 | 1.497 / 81.61 | element 2 |
| 3 | 688.516 | 0.1 | air |  |
| 4 | 41.08 | 4.006 | 1.6968 / 55.46 | element 3 |
| 5 | 195.32 | d5 | air |  |
| 6 | -454.535 | 0.8 | 1.9108 / 35.25 | element 4 |
| 7 | 10.583 | 4.625 | air |  |
| 8 | -30.504 | 0.8 | 1.881 / 40.14 | element 5 |
| 9 | 29.951 | 0.1 | air |  |
| 10 | 22.006 | 2.919 | 1.9229 / 20.88 | element 6 |
| 11 | -61.375 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 15.66 | 4.639 | 1.7308 / 40.5 | element 7, asphere |
| 14 | -48.995 | 2.624 | air | asphere |
| 15 | -48.941 | 0.8 | 1.9037 / 31.31 | element 8 |
| 16 | 12.525 | 7.782 | 1.497 / 81.61 | element 9 |
| 17 | -12.999 | d17 | air |  |
| 18 | -940.006 | 4.2 | 1.5831 / 59.46 | element 10, asphere |
| 19 | -36.781 | d19 | air | asphere |
| 20 | -54.041 | 0.8 | 1.883 / 40.8 | element 11 |
| 21 | 22.058 | 1 | 1.497 / 81.61 | element 12 |
| 22 | 23.898 | 1.948 | air |  |
| 23 | 29.826 | 2.894 | 1.6541 / 39.68 | element 13 |
| 24 | -131.437 | d24 | air |  |
| 25 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 1.6992E-05 | 1.5202E-07 | 1.0224E-08 |
| 14 | 0 | 9.3824E-05 | 3.0875E-07 | 1.2966E-08 |
| 18 | 0 | -1.094E-04 | -6.1173E-07 | 0 |
| 19 | 0 | -1.0586E-04 | -4.3117E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.26 | mm | 0.057 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.00713 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.185 deg, position 1 | 9.72 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 37.58 | mm | 0.15 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 99.05 | mm | 0.396 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.11668). The
  patent means something else, or the number was misread.
