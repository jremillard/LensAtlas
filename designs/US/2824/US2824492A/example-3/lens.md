# Telephoto lens, 6 elements, 1 mm, f/2.5

- lens: US2824492A/example-3
- source: US2824492A
- example: Example 3, page 4 of the PDF
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Telephoto lens". It has 6 elements with spherical surfaces only.
The focal length is 1 mm at f/2.5, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.2055 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.59006 | 0.08962 | 1.5163 / 64 | element 1 |
| 2 | -0.59499 | 0.03142 | 1.6727 / 32.2 | element 2 |
| 3 | 1.88654 | 0.0047 | air |  |
| 4 | 0.30683 | 0.0547 | 1.6228 / 56.9 | element 3 |
| 5 | 0.84308 | 0.39547 | air |  |
| 6 | -0.12739 | 0.02328 | 1.6727 / 32.2 | element 4 |
| 7 | -0.15067 | 0.01164 | 1.623 / 58.1 | element 5 |
| 8 | -0.48094 | 0.06634 | 1.5174 / 52.2 | element 6 |
| 9 | -0.18829 | 0.224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 0.224 | mm | 0.006 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02824492-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
