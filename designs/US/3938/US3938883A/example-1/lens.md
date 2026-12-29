# Camera lens, 9 elements, 100 mm

- lens: US3938883A/example-1
- source: US3938883A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle lens system". It
has 9 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.7 behind surface 11, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.8 | 19.2 | 1.713 / 54 | element 1 |
| 2 | 604.7 | 0.4 | air |  |
| 3 | 103.5 | 6.1 | 1.62041 / 60.3 | element 2 |
| 4 | 43.6 | 23.1 | air |  |
| 5 | 183 | 4.1 | 1.7859 / 44.2 | element 3 |
| 6 | 47.5 | 15.8 | 1.6727 / 32.1 | element 4 |
| 7 | 172.8 | 2 | air |  |
| 8 | 111.4 | 5.3 | 1.6425 / 58.4 | element 5 |
| 9 | 53 | 18.5 | air |  |
| 10 | 113.5 | 43.2 | 1.7432 / 49.4 | element 6 |
| 11 | -91.2 | 10.7 | air |  |
| 12 | -126.2 | 16 | 1.80518 / 25.4 | element 7 |
| 13 | 171.9 | 5.5 | air |  |
| 14 | -563 | 14.3 | 1.52307 / 58.4 | element 8 |
| 15 | -65.3 | 0.4 | air |  |
| 16 | 34680 | 10.8 | 1.6968 / 55.7 | element 9 |
| 17 | -146.9 | 166.5879 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US003938883_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
