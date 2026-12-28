# Camera lens, 6 elements, 100 mm, f/2

- lens: US2683396A/example-1
- source: US2683396A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective system of the gauss type comprising five airspaced
members". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 9.325 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.79 | 6.61 | 1.623 / 58.1 | element 1 |
| 2 | 222.62 | 0.21 | air |  |
| 3 | 43.53 | 8.81 | 1.6779 / 55.3 | element 2 |
| 4 | 158.6 | 3.57 | air |  |
| 5 | 198.03 | 3.84 | 1.6254 / 35.6 | element 3 |
| 6 | 28.98 | 18.35 | air |  |
| 7 | -31.2 | 2.28 | 1.6261 / 39.1 | element 4 |
| 8 | 133.8 | 11.45 | 1.6385 / 55.5 | element 5 |
| 9 | -40.95 | 0.21 | air |  |
| 10 | 221.94 | 6.46 | 1.6385 / 55.5 | element 6 |
| 11 | -84.3 | 72.492 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02683396-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
