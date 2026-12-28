# Camera lens, 5 elements, 30.76 mm, f/2.07

- lens: US20100149663A1/embodiment-1
- source: US20100149663A1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.76
- f_number: 2.07
- half_field_deg: 25.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Digital Imaging Co., Ltd. from the patent "LARGE CALIBER STANDARD LENS". It
has 5 elements and one aspheric surface. The focal length is 30.76 mm at f/2.07, with a half field
of 25.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.875 | 3.34 | 1.6968 / 55.5 | element 1 |
| 2 | 35.4 | 0.29 | air |  |
| 3 | 13.83 | 1.85 | 1.68384 / 31.6 | element 2 |
| 4 | 8.946 | 4.25 | air | asphere |
| 5 | infinity | 5.4 | air | stop |
| 6 | -8.3 | 0.65 | 1.78472 / 25.7 | element 3 |
| 7 | -53.59 | 0.22 | air |  |
| 8 | -37.47 | 3.62 | 1.8042 / 46.5 | element 4 |
| 9 | -11.763 | 0.12 | air |  |
| 10 | 206.3 | 3.5 | 1.883 / 40.8 | element 5 |
| 11 | -26.52 | 21.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0.02 | 1.10721E-05 | 1.837E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.76 | mm | 0.123 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 21.35 | mm | 0.0854 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20100149663_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
