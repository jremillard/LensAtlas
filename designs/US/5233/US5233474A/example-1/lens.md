# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US5233474A/example-1
- source: US5233474A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Wide-angle lens system". It has 5 elements
and one aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 3.571 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1351 | 10.43 | 1.58913 / 61.2 | element 1 |
| 2 | -1509.94 | 0.35 | air |  |
| 3 | 225.4 | 8.34 | 1.62041 / 60.3 | element 2 |
| 4 | 49.74 | 69.55 | air |  |
| 5 | 84.27 | 38.23 | 1.7725 / 49.6 | element 3 |
| 6 | -169.98 | 18.08 | air |  |
| 7 | -84.6 | 6.95 | 1.7847 / 26.2 | element 4, asphere |
| 8 | 124.89 | 2.29 | air |  |
| 9 | 686.55 | 11.14 | 1.7725 / 49.6 | element 5 |
| 10 | -64.47 | 127.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -7.926E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 127.2 | mm | 0.509 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005233474_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 0.35 here, 0.357146 there;
  thickness of surface 3: 8.34 here, 8.35721 there; radius of surface 4: 49.74 here, 49.7504 there;
  thickness of surface 4: 69.55 here, 69.5362 there; radius of surface 5: 84.27 here, 84.2864 there;
  thickness of surface 5: 38.23 here, 38.2146 there; radius of surface 6: 169.98 here, 169.966
  there; thickness of surface 6: 18.08 here, 18.0716 there; radius of surface 7: 84.6 here, 84.6078
  there; thickness of surface 7: 6.95 here, 6.96434 there.
- The Zemax file is 0.28 times as large as the lens in the patent.
