# Camera lens, 12 elements, 34 mm, f/1.85

- lens: US12298593B2/example-6
- source: US12298593B2
- example: Example 6, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.85
- half_field_deg: 34.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 12 elements and 4 aspheric surfaces. The focal
length is 34 mm at f/1.85, with a half field of 34.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3817 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.4574 | 2.4 | 1.50412 / 59.9 | element 1 |
| 2 | 21.4609 | 13.4044 | air | asphere |
| 3 | -105.0871 | 4.5427 | 1.92286 / 20.88 | element 2 |
| 4 | -64.8044 | 3.8789 | air |  |
| 5 | -34.8938 | 2 | 1.632947 / 34.71 | element 3 |
| 6 | 40.3703 | 11.1155 | 1.83481 / 42.73 | element 4 |
| 7 | -48.0907 | 0.2187 | air |  |
| 8 | 31.3856 | 7.6538 | 1.83481 / 42.73 | element 5 |
| 9 | -144.1208 | 1.6 | 1.657414 / 32.27 | element 6 |
| 10 | 31.7227 | 5.4302 | air |  |
| 11 | 28.8127 | 5.341 | 1.49782 / 82.57 | element 7 |
| 12 | infinity | 1.2002 | 1.713322 / 30.66 | element 8 |
| 13 | 55.401 | 4.099 | air |  |
| 14 | infinity | 9.0459 | air | stop |
| 15 | -46.5696 | 1.8 | 1.728267 / 45.36 | element 9, asphere |
| 16 | -592.3084 | 0.2365 | air |  |
| 17 | 51.5274 | 10.3228 | 1.49782 / 82.57 | element 10 |
| 18 | -18.0668 | 3.3432 | air | asphere |
| 19 | -48.0041 | 1.4 | 1.593929 / 38.23 | element 11 |
| 20 | 55.8143 | 2.2498 | air |  |
| 21 | 102.4799 | 3.8639 | 1.906998 / 28.77 | element 12, asphere |
| 22 | -1000 | 17.2535 | air |  |
| 23 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 24 | infinity | 0.9835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 1.12877E-05 | 7.54278E-09 | 3.77786E-11 | -8.64032E-14 | 2.2683E-16 |
| 15 | -1 | -3.85799E-05 | -9.55276E-08 | 2.0221E-10 | -5.21627E-12 | 2.2387E-14 |
| 18 | 0 | 1.16752E-05 | -2.00823E-08 | 2.86154E-10 | -7.78259E-13 | 3.4805E-15 |
| 21 | 0 | 3.63716E-06 | -5.43228E-09 | 2.25434E-11 | -7.54064E-14 | 7.7846E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power |  | 19.83701 | mm | 0.0793 | printed | lens table of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 34.3817 deg | 21.6 | mm | 0.432 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 22.1). The
  patent means something else, or the number was misread.
- The space after surface 10, 13, 14, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
