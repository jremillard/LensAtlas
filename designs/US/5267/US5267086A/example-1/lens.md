# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US5267086A/example-1
- source: US5267086A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Soft focus lens system". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 14.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 8.048 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.631 | 11.59 | 1.65844 / 50.9 | element 1 |
| 2 | 470.382 | 4.7 | 1.78472 / 25.7 | element 2 |
| 3 | 65.33 | 14.39 | air |  |
| 4 | 422.168 | 2.48 | 1.72825 / 28.5 | element 3 |
| 5 | 42.969 | 4.32 | air |  |
| 6 | 63.854 | 6.4 | 1.8044 / 39.6 | element 4 |
| 7 | -111.716 | 4.12 | air |  |
| 8 | 1175.955 | 2.94 | 1.51633 / 64.1 | element 5 |
| 9 | 138.504 | 58.8127 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005267086_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.85361 times as large as the lens in the patent.
