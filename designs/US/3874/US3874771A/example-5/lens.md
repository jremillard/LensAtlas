# Camera lens, 7 elements, 1 mm

- lens: US3874771A/example-5
- source: US3874771A
- example: Example 5 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss-Stiftung, Carl Zeiss from the patent "Photographic objective of the
extended gauss type". It has 7 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.1427 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.88904 | 0.101821 | 1.717 / 47.99 | element 1 |
| 2 | 5.77321 | 0.001177 | air |  |
| 3 | 0.43607 | 0.097113 | 1.78831 / 47.37 | element 2 |
| 4 | 0.68124 | 0.031782 | air |  |
| 5 | 0.94172 | 0.023739 | 1.68893 / 31.17 | element 3 |
| 6 | 0.30648 | 0.285453 | air |  |
| 7 | -0.34637 | 0.022954 | 1.7283 / 28.68 | element 4 |
| 8 | 7.48043 | 0.102998 | 1.78831 / 47.37 | element 5 |
| 9 | -0.60714 | 0.005689 | air |  |
| 10 | -1.74852 | 0.087696 | 1.78831 / 47.37 | element 6 |
| 11 | -0.565 | 0.00255 | air |  |
| 12 | 3.29359 | 0.056698 | 1.744 / 44.77 | element 7 |
| 13 | -2.61616 | 0.70993 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 5 |
| bf | paraxial focus from the last surface of the table |  | 0.70993 | mm | 0.006 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003874771_Example05P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 50 times as large as the lens in the patent.
