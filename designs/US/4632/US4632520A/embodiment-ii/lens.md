# Mirror lens for copying, 3 elements, 100 mm, f/5.6

- lens: US4632520A/embodiment-ii
- source: US4632520A
- example: Embodiment II, in text.md
- type: reproduction lens, mirrors and lenses
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 24.9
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

- Object at a distance of 179.7813 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.571 | 10.587 | 1.49 / 57.2 | element 1, acrylic |
| 2 | -90.395 | 3.29 | air |  |
| 3 | -56.718 | 2.177 | 1.537 / 45 | element 2, Cevian MAS |
| 4 | 119.025 | 0.333 | air |  |
| 5 | 431.74 | 7.036 | 1.49 / 57.2 | element 3, acrylic |
| 6 | -530.09 | -7.036 | mirror | silvered back of the last lens |
| 7 | 431.74 | -0.333 | air |  |
| 8 | 119.025 | -2.177 | 1.537 / 45 | second pass |
| 9 | -56.718 | -3.29 | air |  |
| 10 | -90.395 | -10.587 | 1.49 / 57.2 | second pass |
| 11 | 50.571 | -179.781273 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_abs | focal length, without its sign |  | 100 | mm | 0.4 | printed | table of Embodiment II in text.md |
| conjugate | distance from object to image along the unfolded path | magnification 1:1 | 406.40 | mm | 0.4 | printed | TABLE 1, 20 °C |

## Printed but not compared

- Focal length and distance at 50 °C: see TABLE 1 in [text.md](../text.md). The change of the index with
  the temperature and the expansion of each material are in the table of the lens.
- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Surfaces 7 to 11 are the surfaces 5 to 1 on the way back.
- The patent puts "a stop or a reflecting surface" in the same place of the sequence. So the mirror is
  taken as the stop.
- Check: our calculation gives a focal length of 100.00 mm and, at 1:1, a distance of
  406.41 mm from object to image.
