# Concentric lens with two half mirrors, 40 mm, f/2.7

- lens: US5644436A/example-1
- source: US5644436A
- example: Example 1 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.7
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A thick lens by Olympus for displays worn on the head, or for a camera. Its two curved outer faces
are half mirrors, bent around the pupil of the eye. The light goes through the first, back from the
second, back again from the first, and out through the second. Two glasses with different dispersion
correct the colors. The focal length is 40 mm, with a pupil of 15 mm and a field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 15.
- Half field: 10 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 43.326 | air | stop, pupil |
| 2 | sphere | -443.9127 | 4 | 1.7158 / 29.4 |  |
| 3 | sphere | infinity | 21.915 | 1.5382 / 65.5 |  |
| 4 | sphere | -104.8939 | -21.915 | mirror | second half mirror |
| 5 | sphere | infinity | -4 | 1.7158 / 29.4 |  |
| 6 | sphere | -443.9127 | 4 | mirror | first half mirror |
| 7 | sphere | infinity | 21.915 | 1.5382 / 65.5 |  |
| 8 | sphere | -104.8939 | 6.111 | air | to the image |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.01 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 6.111 | mm | 0.005 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the pupil of the eye to the display, as the patent prints it. The same
  surfaces are passed three times: each pass has its own row.
- Rows 4 and 6 are the reflections at the half mirrors. They transmit 20 to 80 % of the light.
- The patent prints F-number 2.7; focal length over pupil diameter gives 2.67.
- The table was read by an AI from the text of the patent and traced before it was taken.
