# Camera lens, 6 elements, 1 mm, f/4

- lens: US4251133A/example-1
- source: US4251133A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture telephoto-lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1419 | 0.0374 | 1.51633 / 64.1 | element 1 |
| 2 | -0.3945 | 0.0319 | air |  |
| 3 | -0.3455 | 0.0152 | 1.7552 / 27.5 | element 2 |
| 4 | -0.8908 | 0.0011 | air |  |
| 5 | 0.299 | 0.0327 | 1.51633 / 64.1 | element 3 |
| 6 | 2.8154 | 0.2173 | air |  |
| 7 | 0.0879 | 0.0117 | 1.58913 / 61.1 | element 4 |
| 8 | 0.0795 | 0.0507 | air |  |
| 9 | 0.346 | 0.0075 | 1.7552 / 27.5 | element 5, stop |
| 10 | infinity | 0.0061 | 1.713 / 53.9 | element 6 |
| 11 | 0.1777 | 0.3829 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.3829 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04251133-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 0.98777. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The patent has the stop 0.0473 behind surface 8.
- Field: the plots of the patent are labelled up to this angle.
