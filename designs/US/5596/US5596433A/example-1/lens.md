# Headset display with a prism and a concave mirror, 23.78 mm, 35 degrees

- lens: US5596433A/example-1
- source: US5596433A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.78
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a headset display, by Olympus. The light of a small display enters a glass prism
through an aspheric side, passes a half mirror inside, comes back from a concave mirror and then
goes to the eye through a lens. The concave mirror is the back of the prism. From the patent
"Head-mounted image display apparatus having a prism with an aspherical surface".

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
- Half field: 17.5 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, pupil of the eye |
| 2 | sphere | 77.43753 | 3 | 1.51633 / 64.1 |  |
| 3 | sphere | -77.43753 | 0.5 | air |  |
| 4 | sphere | infinity | 26 | 1.51633 / 64.1 |  |
| 5 | sphere | -81.57246 | -24 | mirror | concave mirror on the prism |
| 6 | even asphere | 63.91929 | -2.383824 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 6 | -1 | -6.08643E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.78 | mm | 0.06 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced backward, from the eye to the display, as in the patent. The half mirror
  inside the prism, which sends the light to the eye, is left out: the path is unfolded there.
- The space between the lens and the prism is printed as 5.00000. With 0.5, as in the other six
  examples, the focal length is 23.78 mm and the picture lies exactly on the display, as printed.
  With 5 the focal length is 25.2 mm. 0.5 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
