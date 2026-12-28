# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US4099850A/example-5
- source: US4099850A
- example: Example 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 2.797 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 356.822 | 10.49 | 1.62374 / 47 | element 1 |
| 2 | 2169.231 | 0.35 | air |  |
| 3 | 199.301 | 5.594 | 1.62041 / 60.3 | element 2 |
| 4 | 55.245 | 95.455 | air |  |
| 5 | 84.965 | 9.79 | 1.70154 / 41.1 | element 3 |
| 6 | -187.203 | 19.58 | air |  |
| 7 | -75.15 | 15.734 | 1.7552 / 27.5 | element 4 |
| 8 | 122.028 | 3.846 | air |  |
| 9 | -314.685 | 9.441 | 1.62041 / 60.3 | element 5 |
| 10 | -63.217 | 0.35 | air |  |
| 11 | 286.713 | 8.741 | 1.58913 / 61.2 | element 6 |
| 12 | -174.126 | 137.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 5 |
| bf | paraxial focus from the last surface of the table |  | 137.35 | mm | 0.549 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004099850_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: 75.15 here, 75.1407 there.
- The Zemax file is 0.286 times as large as the lens in the patent.
