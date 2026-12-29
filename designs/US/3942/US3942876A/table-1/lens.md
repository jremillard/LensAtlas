# Telephoto lens, 7 elements, 300 mm, f/4.5

- lens: US3942876A/table-1
- source: US3942876A
- example: TABLE I in text.md, FIG. 1
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens for 35 mm film cameras (24 x 36 mm) by Ellis I. Betensky for Ponder & Best. The
front groups move to focus. The last element, which the patent calls the corrector, stays fixed in
front of the film. Elements 2 and 3 touch along the same radius, so they are treated as a cemented
pair. Its overall length is only 0.7 times the focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9. The patent only says that the stop is in this air space. The middle is a choice.
  It changes no value that is compared.
- Entrance pupil diameter: 66.667. It is the focal length divided by the F-number, at infinity.
- Field: image heights up to 21.6. The patent gives the 24 x 36 mm frame.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

| position | object distance | d13 |
|---|---|---|
| infinity | infinity | 1.22 |
| close | 2134 | 20.491 |

d13 changes when focusing. The object distance is measured from surface 1. This is a reading: the
patent does not say from where it measures it.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.177 | 10 | 1.498 / 66.7 | element 1 |
| 2 | -4025.35 | 0.3 | air |  |
| 3 | 68.91 | 13.3 | 1.533 / 45.9 | element 2 |
| 4 | -177.8 | 0 | air | cemented to the next |
| 5 | -177.8 | 6 | 1.613 / 43.8 | element 3 |
| 6 | infinity | 1.81 | air |  |
| 7 | 3140.932 | 6 | 1.847 / 23.8 | element 4 |
| 8 | 83.236 | 29.136 | air |  |
| 9 | infinity | 29.136 | air | stop |
| 10 | -322.731 | 5.794 | 1.785 / 25.6 | element 5 |
| 11 | -52.222 | 3.796 | air |  |
| 12 | -40.0201 | 6.28 | 1.816 / 44.5 | element 6 |
| 13 | -419.537 | d13 | air |  |
| 14 | 132.6794 | 3.828 | 1.516 / 64 | element 7, corrector |
| 15 | 76.992 | 93.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position infinity | 300 | mm | 1.2 | printed | text next to TABLE I |
| bf | paraxial back focus from the last surface | position infinity | 93.39 | mm | 0.374 | printed | TABLE I |
| f_corrector | focal length of the last element in air |  | -363 | mm | 2.9 | printed | text next to TABLE I |

## Printed but not compared

- Distance from the front to the film, 210, and the telephoto ratio .70: they follow from the table
  by adding and dividing.
- The nearest object distance, 2134: the patent does not say from where it is measured. From the
  table the lens focuses 3322 mm in front of surface 1. That is far from the printed value.
- The "vertex-to-vertex distance" of 126.23 mm: the table gives 116.6 for the lens alone, from
  surface 1 to surface 15.

## Notes

- An AI compared every number of the table with the PDF.
- The table gives a focal length of 298.5 and a back focus of 92.6, a little less than printed. The
  indices have only three decimals. This is why `f` and `bf` are doubtful by about 1%.
- The text has the range of the last air space in the other order: it says 1.22 to 20.491 for
  focusing from 7 feet to infinity. With 1.22 the distance from the front to the film is 210, which
  is what the patent prints for the lens, and 1.22 comes first in the other tables too. So 1.22 is
  taken for infinity.
- Stephen Remillard goes through this patent in the video "Telephoto Prime Lens Design: A Patent
  Study", https://www.youtube.com/watch?v=DPVd1hPC5OQ. It shows results for table IV only, so no
  value here is from it.
