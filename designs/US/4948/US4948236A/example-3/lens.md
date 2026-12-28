# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4948236A/example-3
- source: US4948236A
- example: Example 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Soft-focus lens system". It
has 4 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field
of 20.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 7.858 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.183 | 7.93 | 1.65844 / 50.9 | element 1 |
| 2 | 73.163 | 2.51 | 1.72825 / 28.5 | element 2 |
| 3 | 40.535 | 12.09 | air |  |
| 4 | -244.35 | 2.51 | 1.72825 / 28.5 | element 3 |
| 5 | 45.663 | 3.59 | air |  |
| 6 | 62.808 | 6.26 | 1.8061 / 40.9 | element 4 |
| 7 | -97.182 | 76.2919 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004948236_Example03P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 1.2 times as large as the lens in the patent.
