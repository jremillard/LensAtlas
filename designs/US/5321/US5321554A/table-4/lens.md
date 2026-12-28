# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US5321554A/table-4
- source: US5321554A
- example: Table 4 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Inverse telescopic wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 12.17 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1319.491 | 9.868 | 1.7481 / 52.3 | element 1 |
| 2 | 108.017 | 82.236 | air | conic |
| 3 | 288.869 | 23.026 | 1.713 / 53.93 | element 2 |
| 4 | 147.353 | 108.552 | 1.59507 / 35.51 | element 3 |
| 5 | -1375.554 | 1.315 | air |  |
| 6 | 187.777 | 9.868 | 1.6516 / 58.5 | element 4 |
| 7 | 99.315 | 32.894 | air |  |
| 8 | 212.517 | 16.447 | 1.7481 / 52.3 | element 5 |
| 9 | 83.032 | 114.728 | 1.62004 / 36.27 | element 6 |
| 10 | 217.92 | 1.315 | air |  |
| 11 | 146.295 | 13.157 | 1.5168 / 64.1 | element 7 |
| 12 | -986.512 | 24.342 | air |  |
| 13 | 120.646 | 19.736 | 1.5168 / 64.1 | element 8 |
| 14 | -411.297 | 6.578 | 1.79668 / 45.37 | element 9 |
| 15 | 150.107 | 11.184 | air |  |
| 16 | 800.896 | 4.605 | 1.80384 / 33.92 | element 10 |
| 17 | 127.565 | 34.21 | 1.5168 / 64.1 | element 11 |
| 18 | -136.158 | 1.315 | air |  |
| 19 | 589.798 | 29.605 | 1.5168 / 64.1 | element 12 |
| 20 | -220.87 | 248.442 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 4 |
| bf | paraxial focus from the last surface of the table |  | 248.442 | mm | 0.994 | printed | the lens table of Table 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05321554-4.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.152 times as large as the lens in the patent.
