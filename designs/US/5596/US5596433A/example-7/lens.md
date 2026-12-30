# Headset display with a prism and a concave mirror, 29.89 mm, 50 degrees

- lens: US5596433A/example-7
- source: US5596433A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.89
- half_field_deg: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a headset display, by Olympus. The light of a small display enters a glass prism
through an aspheric side, passes a half mirror inside, comes back from a concave mirror and then
goes to the eye through a lens. The concave mirror is the back of a cemented lens that corrects
color. From the patent "Head-mounted image display apparatus having a prism with an aspherical
surface".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Half field: 25 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, pupil of the eye |
| 2 | sphere | 134.07129 | 5 | 1.51633 / 64.1 |  |
| 3 | sphere | -100.69485 | 0.5 | air |  |
| 4 | sphere | infinity | 30 | 1.51633 / 64.1 |  |
| 5 | sphere | infinity | 0.5 | air |  |
| 6 | sphere | 446.8601 | 0.5 | 1.80517 / 25.4 |  |
| 7 | sphere | 140.56826 | 5.101641 | 1.51633 / 64.1 |  |
| 8 | sphere | -100.02406 | -5.101641 | mirror | concave mirror on the cemented lens |
| 9 | sphere | 140.56826 | -0.5 | 1.80517 / 25.4 |  |
| 10 | sphere | 446.8601 | -0.5 | air |  |
| 11 | sphere | infinity | -28 | 1.51633 / 64.1 |  |
| 12 | even asphere | 16.04635 | -1.463416 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -1 | -1.50592E-04 | 2.0545E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.89 | mm | 0.06 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced backward, from the eye to the display, as in the patent. The half mirror
  inside the prism, which sends the light to the eye, is left out: the path is unfolded there.
- The table was read by an AI from the text of the patent and traced before it was taken.
