# Mirror lens for copying, 2 elements, 100 mm, f/5.6

- lens: US4632520A/embodiment-iv
- source: US4632520A
- example: Embodiment IV, in text.md
- type: reproduction lens, mirrors and lenses
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 18.1
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying or projection by Fuji Photo Optical Co., Ltd. The last lens has a silvered back,
so the light passes all lenses twice and the image lies on the same side as the object. The lenses
are made of two plastics that are chosen so that the focus hardly moves when they get warm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. It is negative after the mirror.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 185.2889 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.297 | 7.191 | 1.49 / 57.2 | element 1, acrylic |
| 2 | -204.253 | 3.018 | air |  |
| 3 | -57.517 | 7.941 | 1.537 / 45 | element 2, Cevian MAS |
| 4 | -472.791 | -7.941 | mirror | silvered back of the last lens |
| 5 | -57.517 | -3.018 | air |  |
| 6 | -204.253 | -7.191 | 1.49 / 57.2 | second pass |
| 7 | 55.297 | -185.288979 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_abs | focal length, without its sign |  | 100 | mm | 0.4 | printed | table of Embodiment IV in text.md |
| conjugate | distance from object to image along the unfolded path | magnification 1:1 | 407.10 | mm | 0.4 | printed | TABLE 1, 20 °C |

## Printed but not compared

- Focal length and distance at 50 °C: see TABLE 1 in [text.md](../text.md). The change of the index with
  the temperature and the expansion of each material are in the table of the lens.
- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Surfaces 5 to 7 are the surfaces 3 to 1 on the way back.
- The patent puts "a stop or a reflecting surface" in the same place of the sequence. So the mirror is
  taken as the stop.
- Check: our calculation gives a focal length of 99.94 mm and, at 1:1, a distance of
  406.88 mm from object to image.
