# Camera lens, 6 elements, 51.6 mm, f/1.8

- lens: US4514051A/reference-lens-ml2
- source: US4514051A
- example: Reference lens ML2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 6 elements with
spherical surfaces only. The focal length is 51.6 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.9 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41 | 4.6 | 1.79631 / 40.8 | element 1 |
| 2 | 197.9 | 0.1 | air |  |
| 3 | 21.4 | 4.7 | 1.78797 / 47.5 | element 2 |
| 4 | 32.6 | 1 | air |  |
| 5 | 51 | 1.1 | 1.74 / 28.2 | element 3 |
| 6 | 16.2 | 13.1 | air |  |
| 7 | -16.5 | 1.3 | 1.74 / 28.2 | element 4 |
| 8 | -100 | 5.4 | 1.74443 / 49.5 | element 5 |
| 9 | -20.64 | 0.1 | air |  |
| 10 | 204.3 | 3.45 | 1.79631 / 40.8 | element 6 |
| 11 | -49.65 | 37.60538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | the lens table of Reference lens ML2 |
| bf | paraxial focus from the last surface of the table |  | 37.60538 | mm | 0.15 | printed | the lens table of Reference lens ML2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004514051_ExampleML02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 10 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- Field: the patent has plots only with the converter behind this lens.
