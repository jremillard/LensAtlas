# Camera lens, 6 elements, 15.957 mm

- lens: US4647161A/embodiment-1
- source: US4647161A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.957
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 15.957 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 8.6 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.23 | 1.33 | 1.62041 / 60.33 | element 1 |
| 2 | 18.18 | 11.83 | air |  |
| 3 | 120 | 1.7 | 1.63854 / 55.42 | element 2 |
| 4 | 13.3 | 17.8 | air |  |
| 5 | 15.3 | 3.2 | 1.65446 / 33.65 | element 3 |
| 6 | 70 | 10.86 | air |  |
| 7 | 47 | 3.5 | 1.5168 / 64.17 | element 4 |
| 8 | -8.34 | 1.55 | 1.80518 / 25.43 | element 5 |
| 9 | -22.8 | 0.1 | air |  |
| 10 | -35.7 | 1.5 | 1.6727 / 32.21 | element 6 |
| 11 | -24 | 36.9697 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.957 | mm | 0.0638 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 36.9697 | mm | 0.148 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04647161-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 10: 1.6727 here, 1.80518 or 1.80518
  there.
