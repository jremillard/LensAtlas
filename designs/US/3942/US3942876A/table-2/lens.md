# Telephoto lens, 6 elements, 135 mm, f/2.3

- lens: US3942876A/table-2
- source: US3942876A
- example: TABLE II in text.md, FIG. 3
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 135
- f_number: 2.3
- half_field_deg: 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens for 35 mm film cameras (24 x 36 mm) by Ellis I. Betensky for Ponder & Best. The
front groups move to focus. The last element, which the patent calls the corrector, stays fixed in
front of the film. The corrector is a weak negative meniscus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7. The patent only says that the stop is in this air space. The middle is a choice.
  It changes no value that is compared.
- Entrance pupil diameter: 58.696. It is the focal length divided by the F-number, at infinity.
- Field: image heights up to 21.6. The patent gives the 24 x 36 mm frame.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 |
|---|---|---|
| infinity | infinity | 0.87 |
| close | 1500 | 10.4 |

d11 changes when focusing. The object distance is measured from surface 1. This is a reading: the
patent does not say from where it measures it.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.6583 | 12.15 | 1.6228 / 56.9 | element 1 |
| 2 | -3538.8 | 0.34 | air |  |
| 3 | 45.5236 | 11.13 | 1.5168 / 64.2 | element 2 |
| 4 | 77.8311 | 4.64 | air |  |
| 5 | -145.2645 | 3.51 | 1.80518 / 25.5 | element 3 |
| 6 | 35.1509 | 9.61 | air |  |
| 7 | infinity | 9.61 | air | stop |
| 8 | 95.1885 | 6.93 | 1.64769 / 33.8 | element 4 |
| 9 | -44.2681 | 4.58 | air |  |
| 10 | -37.3576 | 2 | 1.6223 / 53.1 | element 5 |
| 11 | -95.1509 | d11 | air |  |
| 12 | 62.1185 | 2 | 1.54814 / 45.8 | element 6, corrector |
| 13 | 44.4264 | 59.67 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position infinity | 135 | mm | 0.54 | printed | text next to TABLE II |
| bf | paraxial back focus from the last surface | position infinity | 59.67 | mm | 0.239 | printed | TABLE II |
| f_corrector | focal length of the last element in air |  | -296.4 | mm | 2.37 | printed | text next to TABLE II |

## Printed but not compared

- Distance from the front to the film, 127.04, and the telephoto ratio .94: they follow from the
  table by adding and dividing.
- The nearest object distance, 1500: the patent does not say from where it is measured. From the
  table the lens focuses 1472 mm in front of surface 1. That is 1.9% less than printed.

## Notes

- An AI compared every number of the table with the PDF.
- Stephen Remillard goes through this patent in the video "Telephoto Prime Lens Design: A Patent
  Study", https://www.youtube.com/watch?v=DPVd1hPC5OQ. It shows results for table IV only, so no
  value here is from it.
