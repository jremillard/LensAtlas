# Zoom lens, 5 elements, 3.366 to 9.222 mm, f/4.22 to 7.1

- lens: US8472125B2/example-3
- source: US8472125B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.366 to 9.222
- f_number: 4.22 to 7.1
- half_field_deg: 48.42 to 24.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.366
to 9.222 mm at f/4.22 to 7.1, with a half field of 48.42 to 24.21 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1976 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.366 | 4.221 | 48.423 | 4.405 | 0.504 | 0.308 |
| 2 | 6.548 | 5.999 | 24.2115 | 1.723 | 0.737 | 2.74 |
| 3 | 9.222 | 7.1 | 24.2115 | 0.594 | 1.202 | 3.396 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6174 | 0.7 | 1.7545 / 51.56 | element 1, asphere |
| 2 | 2.2996 | d2 | air | asphere |
| 3 | 2.1497 | 1.2848 | 1.64015 / 59.06 | element 2, asphere |
| 4 | 21.027 | 0.4424 | air | asphere |
| 5 | 5 | 0.3952 | air |  |
| 6 | 7.1112 | 1.1498 | 1.57859 / 61.27 | element 3, asphere |
| 7 | -2.776 | d7 | air | asphere |
| 8 | -1.6781 | 0.6 | 1.99442 / 20.65 | element 4, asphere |
| 9 | -10.2655 | 1.5132 | air | asphere |
| 10 | 23.3814 | 1.5224 | 2.0017 / 20.59 | element 5, asphere |
| 11 | -11.3 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.59195E-03 | -8.94631E-05 | -3.24372E-06 | 3.79659E-07 |
| 2 | 0 | 2.97022E-03 | 2.87666E-04 | 4.038E-05 | -2.37724E-05 |
| 3 | 0 | -1.953E-04 | 1.02292E-03 | -2.4924E-04 | 1.85337E-04 |
| 4 | 0 | 1.20109E-02 | 8.33971E-04 | 5.94627E-04 | 2.18635E-04 |
| 6 | 0 | -3.0192E-02 | -2.18034E-02 | 5.21537E-03 | -1.78632E-02 |
| 7 | 0 | -3.79732E-02 | -7.92555E-03 | -3.94979E-04 | -2.63545E-03 |
| 8 | 0 | -1.32718E-02 | 1.87234E-02 | 9.22477E-03 | -4.03894E-03 |
| 9 | 0 | -1.63399E-03 | 1.23796E-02 | -2.20081E-03 | 5.96643E-05 |
| 10 | 0 | -5.3758E-03 | 4.30194E-04 | -1.21108E-05 | 1.28388E-07 |
| 11 | 0 | -2.8154E-03 | 3.47505E-05 | 8.45659E-06 | -4.49837E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.366 | mm | 0.0135 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.798 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 48.423 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.548 | mm | 0.0262 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.222 | mm | 0.0369 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.804379). The
  patent means something else, or the number was misread.
