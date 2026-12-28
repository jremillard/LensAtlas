# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4124276A/embodiment-3
- source: US4124276A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Soft focus lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 5.237 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.717 | 8.64 | 1.7495 / 50.1 | element 1 |
| 2 | 995.518 | 9.37 | air |  |
| 3 | -71.607 | 3.22 | 1.6398 / 34.7 | element 2 |
| 4 | 35.967 | 7.39 | air |  |
| 5 | 650.716 | 2.53 | 1.54072 / 46.8 | element 3 |
| 6 | 35.711 | 10.69 | 1.72 / 52.1 | element 4 |
| 7 | -54.216 | 2.76 | air |  |
| 8 | -49.647 | 5.78 | 1.6968 / 55.5 | element 5 |
| 9 | -34.73 | 2.44 | air |  |
| 10 | -31.559 | 3.22 | 1.57616 / 41.4 | element 6 |
| 11 | -48.743 | 75.797 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US004124276_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 7: 2.76 here, 1.58823 there;
  thickness of surface 9: 2.44 here, 3.61176 there.
