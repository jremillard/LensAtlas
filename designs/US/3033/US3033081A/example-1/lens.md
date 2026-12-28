# Telephoto lens, 6 elements, 1 mm, f/2

- lens: US3033081A/example-1
- source: US3033081A
- example: Example 1, page 3 of the PDF
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Photographic tele-objective". It has 6 elements with spherical
surfaces only. The focal length is 1 mm at f/2, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.1112 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.61183 | 0.07492 | 1.62041 / 60.3 | element 1 |
| 2 | 7.46413 | 0.00085 | air |  |
| 3 | 0.34634 | 0.05623 | 1.62041 / 60.3 | element 2 |
| 4 | 0.65803 | 0.04023 | air |  |
| 5 | 0.70437 | 0.14808 | 1.51009 / 63.4 | element 3 |
| 6 | -2.51018 | 0.01339 | 1.72825 / 28.3 | element 4 |
| 7 | 0.22914 | 0.22123 | air |  |
| 8 | 0.72151 | 0.02677 | 1.7234 / 38 | element 5 |
| 9 | 0.29815 | 0.08923 | 1.72825 / 28.3 | element 6 |
| 10 | 4.53777 | 0.31813 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.31813 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03033081-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
