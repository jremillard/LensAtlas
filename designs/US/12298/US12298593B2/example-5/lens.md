# Camera lens, 12 elements, 27 mm, f/1.85

- lens: US12298593B2/example-5
- source: US12298593B2
- example: Example 5, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27
- f_number: 1.85
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 12 elements and 4 aspheric surfaces. The focal
length is 27 mm at f/1.85, with a half field of 40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0518 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 397.0808 | 2.5 | 1.655234 / 44.96 | element 1 |
| 2 | 41.1626 | 4.3963 | air |  |
| 3 | 63.8851 | 2 | 1.556354 / 55.3 | element 2 |
| 4 | 19.8504 | 11.8696 | air | asphere |
| 5 | -335.912 | 3.4498 | 1.891325 / 32.78 | element 3 |
| 6 | -92.0502 | 2.6562 | air |  |
| 7 | -66.8872 | 1.9012 | 1.62004 / 36.4 | element 4 |
| 8 | 29.5548 | 8.8222 | 1.8515 / 40.78 | element 5 |
| 9 | -2141.5083 | 1.8071 | air |  |
| 10 | 44.7902 | 5.3588 | 1.8515 / 40.78 | element 6 |
| 11 | -299.4337 | 5.9402 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 44.5714 | 5.4239 | 1.49782 / 82.57 | element 7 |
| 14 | -78.9223 | 2.8047 | 1.80518 / 25.45 | element 8 |
| 15 | 160.0738 | 4.0055 | air |  |
| 16 | infinity | 8.4916 | air |  |
| 17 | -46.7376 | 2.0809 | 1.860999 / 37.1 | element 9, asphere |
| 18 | -42.7565 | 1.393 | air |  |
| 19 | 262.5587 | 7.2654 | 1.49782 / 82.57 | element 10 |
| 20 | -18.8498 | 3.8298 | air |  |
| 21 | -30.1253 | 1.3 | 1.68948 / 31.02 | element 11, asphere |
| 22 | 40.4709 | 1.9883 | air |  |
| 23 | 37.2836 | 3.3332 | 1.80835 / 40.55 | element 12, asphere |
| 24 | infinity | 19.7825 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 26 | infinity | 1.0059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 9.77757E-06 | -1.86856E-10 | 3.61428E-11 | -7.97773E-14 | 9.5711E-17 |
| 17 | -1 | -3.98939E-05 | -3.97571E-08 | -4.9476E-10 | 2.83561E-12 | -2.0949E-14 |
| 21 | 1.6936 | 1.0381E-04 | -7.47656E-07 | 5.22059E-09 | -2.3293E-11 | 4.6411E-14 |
| 23 | 0 | -6.38484E-05 | 4.30545E-07 | -2.33889E-09 | 8.08344E-12 | -1.2063E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.38833 | mm | 0.0896 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 23.6863). The
  patent means something else, or the number was misread.
- The space after surface 11, 15, 16, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
