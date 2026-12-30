# Concentric lens with two half mirrors, 20 mm, f/2.5

- lens: US5644436A/example-8
- source: US5644436A
- example: Example 8 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A thick lens by Olympus for displays worn on the head, or for a camera. Its two curved outer faces
are half mirrors, bent around the pupil of the eye. The light goes through the first, back from the
second, back again from the first, and out through the second. Two glasses with different dispersion
correct the colors. The focal length is 20 mm, with a pupil of 8 mm and a field of 80 degrees. Two
more lenses are cemented to its outer faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Half field: 40 degrees.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6.998 | air | stop, pupil |
| 2 | sphere | infinity | 18 | 1.5163 / 64.1 |  |
| 3 | sphere | -39.2062 | 0.75 | 1.6209 / 37.3 |  |
| 4 | sphere | infinity | 10.033 | 1.648 / 55.3 |  |
| 5 | sphere | -37.5176 | -10.033 | mirror | second half mirror |
| 6 | sphere | infinity | -0.75 | 1.6209 / 37.3 |  |
| 7 | sphere | -39.2062 | 0.75 | mirror | first half mirror |
| 8 | sphere | infinity | 10.033 | 1.648 / 55.3 |  |
| 9 | sphere | -37.5176 | 0.75 | 1.5163 / 64.1 |  |
| 10 | sphere | infinity | 2 | air | to the image |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.01 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 2 | mm | 0.005 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the pupil of the eye to the display, as the patent prints it. The same
  surfaces are passed three times: each pass has its own row.
- Rows 5 and 7 are the reflections at the half mirrors. They transmit 20 to 80 % of the light.
- The patent prints F-number 2.5; focal length over pupil diameter gives 2.50.
- The table was read by an AI from the text of the patent and traced before it was taken.
