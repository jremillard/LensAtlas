# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US3012476A/example-1
- source: US3012476A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 100 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 10.25 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.062 | 12.25 | 1.79128 / 47.4 | element 1 |
| 2 | 418.915 | 2.5 | air |  |
| 3 | 42.327 | 14.75 | 1.64515 / 57.8 | element 2 |
| 4 | 150.094 | 5.596 | 1.69416 / 30.9 | element 3 |
| 5 | 30.002 | 20.25 | air |  |
| 6 | -38.777 | 4.058 | 1.67158 / 32.9 | element 4 |
| 7 | 81.631 | 15.25 | 1.74793 / 44.7 | element 5 |
| 8 | -58.885 | 0.5 | air |  |
| 9 | 583.188 | 6.75 | 1.79128 / 47.4 | element 6 |
| 10 | -176.5 | 0.5 | air |  |
| 11 | 300.246 | 5.096 | 1.79128 / 47.4 | element 7 |
| 12 | -400.825 | 54.4221 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03012476-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.69416 here, 1.68893 there; index of
  surface 7: 1.74793 here, 1.744 or 1.744 there.
