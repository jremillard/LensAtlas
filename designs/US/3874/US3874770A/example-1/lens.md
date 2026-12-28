# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US3874770A/example-1
- source: US3874770A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Retrofocus type wide-angle photographic lens".
It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 4.891 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.333 | 5.556 | 1.51454 / 54.6 | element 1 |
| 2 | 42.083 | 22.222 | air |  |
| 3 | -258.333 | 27.778 | 1.5168 / 64.2 | element 2 |
| 4 | -233.333 | 0.278 | air |  |
| 5 | 73.056 | 37.5 | 1.713 / 53.9 | element 3 |
| 6 | -133.889 | 17.222 | air |  |
| 7 | -59.028 | 4.167 | 1.71736 / 29.5 | element 4 |
| 8 | 116.667 | 3.75 | air |  |
| 9 | -123.611 | 7.5 | 1.74443 / 49.4 | element 5 |
| 10 | -49.167 | 0.278 | air |  |
| 11 | 277.778 | 6.944 | 1.62041 / 60.3 | element 6 |
| 12 | -188.669 | 107.289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 107.289 | mm | 0.429 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003874770_Example01_Tale38.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 5.556 here, 5.55709 there;
  thickness of surface 4: 0.278 here, 0.27714 there; thickness of surface 7: 4.167 here, 4.16567
  there; thickness of surface 8: 3.75 here, 3.75139 there; thickness of surface 10: 0.278 here,
  0.27714 there; thickness of surface 11: 6.944 here, 6.94279 there; radius of surface 5: 73.056
  here, 70.0565 there.
- The Zemax file is 0.35 times as large as the lens in the patent.
