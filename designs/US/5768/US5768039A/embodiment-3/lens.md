# Eyepiece of a headset with two half mirrors, 10 mm, 60 degrees

- lens: US5768039A/embodiment-3
- source: US5768039A
- example: Third Embodiment
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 2.0
- half_field_deg: 30.0
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: a meniscus lens and a small aspheric lens
near the display. Two curved half mirrors fold the light: it goes through the first, is reflected at
the second, then at the first, and leaves through the second. That makes the lens very short. The
table runs from the eye to the display.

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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11.423 | air | stop, pupil of the eye |
| 2 | sphere | -14.4225 | 4.817 | 1.5163 / 64.1 |  |
| 3 | sphere | -14.9832 | -4.817 | mirror | half mirror |
| 4 | sphere | -14.4225 | 4.817 | mirror | half mirror |
| 5 | sphere | -14.9832 | 0.046 | air |  |
| 6 | even asphere | 12.5539 | 0.914 | 1.5163 / 64.1 |  |
| 7 | sphere | 110.7802 | 1.857 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -3.52385E-04 | -2.13608E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | text of the embodiment |
| bf | distance of the display from the last surface | object at infinity | 1.857 | mm | 0.0074 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Each pass through a half mirror or a reflection there keeps at most half of the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
