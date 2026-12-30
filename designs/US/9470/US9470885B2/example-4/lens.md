# Eyepiece for an electronic viewfinder, 4 elements, 23.16 mm

- lens: US9470885B2/example-4
- source: US9470885B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.16
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Eyepiece optical system and
optical apparatus". It has 4 elements with spherical surfaces only. The focal length is 23.16 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: not given in the text.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.2 | air | stop |
| 2 | -240 | 1 | 1.49108 / 57.57 |  |
| 3 | -200 | 1.8 | air |  |
| 4 | 78 | 4.5 | 1.804 / 46.58 |  |
| 5 | -14 | 1.2 | 1.84666 / 23.78 |  |
| 6 | -38 | 0.3 | air |  |
| 7 | 29.5 | 2.2 | 1.5168 / 64.14 |  |
| 8 | 175 | 20.2 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.16 | mm | 0.2316 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 20.2 | mm | 0.079 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 9 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- The printed focal length of 23.16 mm belongs to the lens without the thin protecting lens, or is
  rounded; the table gives 22.97 mm.
- A thin lens of nearly no power in front of the eye keeps dust out; its bent faces send reflections
  out of the way.
- The table was read by an AI from the text of the patent and traced before it was taken.
