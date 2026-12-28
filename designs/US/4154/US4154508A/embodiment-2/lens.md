# Telephoto lens, 6 elements, 300 mm, f/4.5

- lens: US4154508A/embodiment-2
- source: US4154508A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 6 elements
with spherical surfaces only. The focal length is 300 mm at f/4.5, with a half field of 4.08
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 69.3 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.083 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106 | 11 | 1.48606 / 81.9 | element 1 |
| 2 | -151 | 4 | air |  |
| 3 | -144 | 3 | 1.744 / 44.9 | element 2 |
| 4 | 130 | 12 | 1.6393 / 45 | element 3 |
| 5 | 650 | 1 | air |  |
| 6 | 95 | 7.7 | 1.48606 / 81.9 | element 4 |
| 7 | 878.8 | 119.3 | air |  |
| 8 | -43 | 1 | 1.62041 / 60.3 | element 5 |
| 9 | 150 | 3.5 | 1.62004 / 36.3 | element 6 |
| 10 | -104.82 | 70.0535 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004154508_Example02MLP.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The site has the same lens a second time: `US004154508_Example02P.zmx`.
