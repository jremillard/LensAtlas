# Concentric lens with two half mirrors, 40 mm, f/6.7

- lens: US5644436A/example-4
- source: US5644436A
- example: Example 4 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A thick lens by Olympus for displays worn on the head, or for a camera. Its two curved outer faces
are half mirrors, bent around the pupil of the eye. The light goes through the first, back from the
second, back again from the first, and out through the second. Two glasses with different dispersion
correct the colors. The focal length is 40 mm, with a pupil of 6 mm and a field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Half field: 40 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 33.277 | air | stop, pupil |
| 2 | sphere | -54.0726 | 4 | 1.5181 / 55.8 |  |
| 3 | sphere | infinity | 15.236 | 1.5227 / 66.8 |  |
| 4 | sphere | -56.9032 | -15.236 | mirror | second half mirror |
| 5 | sphere | infinity | -4 | 1.5181 / 55.8 |  |
| 6 | sphere | -54.0726 | 4 | mirror | first half mirror |
| 7 | sphere | infinity | 15.236 | 1.5227 / 66.8 |  |
| 8 | sphere | -56.9032 | 7.59 | air | to the image |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.01 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 7.59 | mm | 0.005 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the pupil of the eye to the display, as the patent prints it. The same
  surfaces are passed three times: each pass has its own row.
- Rows 4 and 6 are the reflections at the half mirrors. They transmit 20 to 80 % of the light.
- The patent prints F-number 6.7; focal length over pupil diameter gives 6.67.
- The table was read by an AI from the text of the patent and traced before it was taken.
