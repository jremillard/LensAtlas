# Camera lens, 5 elements, 1 mm

- lens: US3749478A/example-2
- source: US3749478A
- example: Example 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 12.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "LENS SYSTEM HAVING A LARGE
APERTURE AND LONG FOCAL LENGTH". It has 5 elements with spherical surfaces only. The focal length is
1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1127 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4011 | 0.0472 | 1.58913 / 61.11 | element 1 |
| 2 | 2.3231 | 0.0042 | air |  |
| 3 | 0.3213 | 0.0336 | 1.56873 / 63.16 | element 2 |
| 4 | 0.5016 | 0.0025 | air |  |
| 5 | 0.3406 | 0.0639 | 1.70154 / 41.1 | element 3 |
| 6 | 0.4159 | 0.0261 | air |  |
| 7 | 0.845 | 0.0389 | 1.7847 / 26.22 | element 4 |
| 8 | 0.196 | 0.2578 | air |  |
| 9 | 0.6486 | 0.0255 | 1.7847 / 26.22 | element 5 |
| 10 | 1.7995 | 0.4287 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003749478_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 100 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to 12°10'.
- Aperture: the plots of the patent are labelled with this F-number.
