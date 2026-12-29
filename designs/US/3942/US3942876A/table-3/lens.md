# Telephoto lens, 6 elements, 135 mm, f/2.3

- lens: US3942876A/table-3
- source: US3942876A
- example: TABLE III in text.md, FIG. 4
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
front of the film. It is the only one of the five designs with a positive corrector.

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
| infinity | infinity | 1 |
| close | 1606 | 18.321 |

d11 changes when focusing. The object distance is measured from surface 1. This is a reading: the
patent does not say from where it measures it.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.237 | 12.918 | 1.623 / 56.9 | element 1 |
| 2 | 759.41 | 3.977 | air |  |
| 3 | 40.464 | 8.653 | 1.498 / 65.1 | element 2 |
| 4 | 103.15 | 3.806 | air |  |
| 5 | -317.56 | 4 | 1.805 / 25.5 | element 3 |
| 6 | 36.719 | 11.7335 | air |  |
| 7 | infinity | 11.7335 | air | stop |
| 8 | 101.995 | 6.936 | 1.699 / 30.1 | element 4 |
| 9 | -64.646 | 15.544 | air |  |
| 10 | -41.418 | 2.8 | 1.806 / 40.7 | element 5 |
| 11 | -645.29 | d11 | air |  |
| 12 | -187.767 | 3.4 | 1.596 / 39.2 | element 6, corrector |
| 13 | -96.478 | 40.485 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position infinity | 135 | mm | 0.54 | printed | text next to TABLE III |
| bf | paraxial back focus from the last surface | position infinity | 40.485 | mm | 0.162 | printed | TABLE III |
| f_corrector | focal length of the last element in air |  | 327 | mm | 2.62 | printed | text next to TABLE III |

## Printed but not compared

- Distance from the front to the film, 126.99, and the telephoto ratio .94: they follow from the
  table by adding and dividing.
- The nearest object distance, 1606: the patent does not say from where it is measured. From the
  table the lens focuses 1604 mm in front of surface 1. That agrees within 0.2%.

## Notes

- An AI compared every number of the table with the PDF.
- Stephen Remillard goes through this patent in the video "Telephoto Prime Lens Design: A Patent
  Study", https://www.youtube.com/watch?v=DPVd1hPC5OQ. It shows results for table IV only, so no
  value here is from it.
