# Ultrafiche reader lens, 7 mm F/1.2

- lens: US3998528A/table-1
- source: US3998528A
- example: Table 1 and claim 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.91
- f_number: 1.2
- half_field_deg: 12.88
- magnification: -0.00588
- wavelength_um: 0.5893
- reading: AI

## Description

A lens that enlarges the tiny pictures of an ultrafiche about 170 times onto the screen of a reader,
by Bell & Howell. The table runs from the screen to the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the D line (589.3 nm), the Abbe number as printed.

## System

- Object at a distance of 1135.967 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1.2 (focal length divided by entrance pupil diameter).
- Half field: 12.88 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.6208 | 2.286 | 1.785 / 25.7 |  |
| 2 | -301.752 | 12.8016 | air |  |
| 3 | 19.1008 | 1.27 | 1.691 / 54.7 |  |
| 4 | 8.9154 | 34.4678 | air |  |
| 5 | 67.93992 | 4.064 | 1.734 / 51.7 |  |
| 6 | -13.4112 | 0.70866 | air |  |
| 7 | -11.7348 | 1.016 | 1.805 / 25.4 |  |
| 8 | -39.5986 | 0.127 | air |  |
| 9 | 18.1229 | 6.8834 | 1.734 / 51.7 |  |
| 10 | -35.6108 | 0.127 | air |  |
| 11 | 9.6012 | 2.54 | 1.734 / 51.7 |  |
| 12 | 85.29066 | 0.0508 | air |  |
| 13 | 195.6308 | 4.7498 | 1.805 / 25.4 |  |
| 14 | 7.366 | 1.3716 | air |  |
| 15 | infinity | 3.1496 | 1.52 | cover glass over the film |
| 16 | infinity | 0.04046984 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9063 | mm | 0.03 | printed | claim 1: EFL 0.2719 inch, 6.91 mm |
| enlargement | magnification from film to screen |  | 170 |  | 2 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radii: the patent marks a surface as + if it is convex and as - if it is concave, seen from
  outside the lens. The usual signs were made from that: every second radius is turned round. With
  them the focal length and the magnification of 170 fit, and the light on the axis meets within
  0.08 wavelengths at NA 0.41, so the table is right.
- All lengths are printed in inches and multiplied by 25.4 here.
- The patent gives no index for the cover glass ("0-S8 - .563"). 1.52 is a choice; with it the image
  lies on the far side of the glass within 0.04 mm, as the text says.
- Object distance: calculated from the printed 47.7 inches from screen to film.
- A back focus of 0.1803 inch is printed too. It does not fit any meaning of the table: with the
  glass the distance is 0.178 inch, without it 0.136 inch.
- Stop: neither the table nor the text names one.
- Magnification: -0.00588 follows from the table and the object distance. Printed is 170 from film
  to screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
