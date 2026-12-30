# Head-mounted display with a prism and a concave mirror, 25.5 mm, example 5

- lens: US5805341A/example-5
- source: US5805341A
- example: Example 5 in text.md
- type: head-mounted display
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A display that is worn on the head, by Olympus. A block of plastic holds the half mirror and the
concave mirror. The two eyes see two displays through lenses whose curved pictures fit together
where they overlap. The lens is traced backwards, as in the patent: from the pupil of the eye to the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | pupil of the eye |
| 2 | sphere | infinity | 11.25 | 1.5254 | front of the prism |
| 3 | sphere | infinity | -12.75 | mirror | half mirror inside the prism, tilted by 45° in the patent, drawn unfolded |
| 4 | sphere | 77.211 | 23.75 | mirror | concave mirror, back of the prism |
| 5 | even asphere | 681.335 | 8.463 | air | lower face of the prism |
| 6 | sphere | infinity | 1.02 | 1.51633 | cover glass and polarizer |
| 7 | sphere | infinity |  |  | image |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.7647E-05 | -9.98615E-08 | 9.7E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | paraxial distance of the display from surface 6 | object at -1000 from surface 1 (virtual) | 1.02 | mm | 0.06 | printed | separation of surface 6 in the table, text.md |
| petzval_radius | radius of the Petzval surface, absolute value |  | 57 | mm | 0.5 | printed | text of Example 5, text.md |
| magnification | magnification from the display to the picture 1 m in front of the eye, absolute value |  | 39 |  | 0.8 | printed | text of Example 5, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the picture that the eye sees. Traced backwards it is a virtual object: the light
  runs towards a point in front of the eye, so its distance is negative.
- The half mirror stands at 45°. Because it is flat, it only bends the axis; here the axis is drawn
  straight, so the half mirror is a flat mirror at a right angle to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
