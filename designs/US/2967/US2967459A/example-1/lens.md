# Camera lens, 6 elements, 1 mm, f/3.5

- lens: US2967459A/example-1
- source: US2967459A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic wide angle objective". It has 6 elements with spherical
surfaces only. The focal length is 1 mm at f/3.5, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.0324 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.28417 | 0.08596 | 1.6935 / 53.4 | element 1 |
| 2 | infinity | 0.02686 | 1.62374 / 47 | element 2 |
| 3 | 0.20166 | 0.02177 | air |  |
| 4 | 0.40762 | 0.05174 | 1.54869 / 45.4 | element 3 |
| 5 | 0.81033 | 0.07239 | air |  |
| 6 | -0.55519 | 0.03506 | 1.52944 / 51.8 | element 4 |
| 7 | -0.26899 | 0.01357 | air |  |
| 8 | -0.20426 | 0.02375 | 1.64769 / 33.9 | element 5 |
| 9 | infinity | 0.12045 | 1.717 / 47.9 | element 6 |
| 10 | -0.28363 | 0.8649 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.8649 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02967459-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
