# Camera lens, 8 elements, 1 mm, f/2

- lens: US3507558A/example-1
- source: US3507558A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "CAMERA LENS OF A LARGE APERTURE RATIO HAVING LONG BACK FOCUS". It has
8 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.05592 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2117 | 0.10833 | 1.713 / 53.9 | element 1 |
| 2 | infinity | 0.00278 | air |  |
| 3 | 1.3889 | 0.06111 | 1.5168 / 64.2 | element 2 |
| 4 | 0.4778 | 0.31111 | air |  |
| 5 | 0.8945 | 0.22778 | 1.66755 / 41.9 | element 3 |
| 6 | -1.5278 | 0.29167 | 1.51454 / 54.62 | element 4 |
| 7 | 0.9444 | 0.14722 | air |  |
| 8 | -0.5992 | 0.02778 | 1.7847 / 26.1 | element 5 |
| 9 | 1.0775 | 0.19444 | 1.74443 / 49.4 | element 6 |
| 10 | -0.7172 | 0.00278 | air |  |
| 11 | -3.0556 | 0.08333 | 1.76684 / 46.2 | element 7 |
| 12 | -1.0691 | 0.00278 | air |  |
| 13 | 3.6111 | 0.06944 | 1.744 / 44.9 | element 8 |
| 14 | -2.1958 | 1.1337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.1337 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003507558_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
