# Camera lens, 10 elements, 36 mm

- lens: US4266860A/embodiment-2
- source: US4266860A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: not given
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system having shortened
closeup focal length". It has 10 elements with spherical surfaces only. The focal length is 36 mm,
with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 0.05 behind surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.849 | 8.2 | 1.60323 / 42.5 | element 1 |
| 2 | -1037.164 | 0.7 | air |  |
| 3 | 1000 | 1.5 | 1.6779 / 55.5 | element 2 |
| 4 | 23.9 | 6.8 | air |  |
| 5 | 178.734 | 1.5 | 1.713 / 53.9 | element 3 |
| 6 | 42.672 | 5.7 | air |  |
| 7 | 34.11 | 3.9 | 1.59507 / 35.6 | element 4 |
| 8 | 81.925 | 33.45 | air |  |
| 9 | 72.84 | 3.5 | 1.62041 / 60.3 | element 5 |
| 10 | -72.84 | 1 | 1.80518 / 25.5 | element 6 |
| 11 | -144.173 | 0.1 | air |  |
| 12 | 26.644 | 4.9 | 1.51118 / 50.9 | element 7 |
| 13 | 246 | 0.1 | air |  |
| 14 | 20.743 | 4.5 | 1.5168 / 64.2 | element 8 |
| 15 | 27.99 | 3.9 | air |  |
| 16 | -370.855 | 1.5 | 1.80518 / 25.5 | element 9 |
| 17 | 18.7 | 5.2 | air |  |
| 18 | 64.66 | 3.8 | 1.64831 / 33.8 | element 10 |
| 19 | -39.168 | 43.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 43.7 | mm | 0.175 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004266860_Example02P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
