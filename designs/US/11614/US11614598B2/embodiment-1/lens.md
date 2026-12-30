# Miniature camera lens, 1 element, f/1.7

- lens: US11614598B2/embodiment-1
- source: US11614598B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical system". It has
1 element and one aspheric surface. It takes a picture of a finger through the glass of a phone
screen: the finger lies on surface 1, behind the glass comes a plate with a hole pattern (surface
3), then the single lens and a color filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 4.
- F-number 1.7 (focal length divided by entrance pupil diameter).
- Field: object heights up to 3.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.52 / 64.2 | glass screen |
| 2 | infinity | 0.85 | air |  |
| 3 | infinity | 0.855 | air | interference screen |
| 4 | infinity | 0.4421 | 1.64 / 23.2 | element 1, stop |
| 5 | -0.28 | 0.3463 | air | asphere |
| 6 | infinity | 0.21 | 1.52 / 64.2 | color filter |
| 7 | infinity | 0.0317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -0.7998 | -2.3824E-01 | 1.4353E-02 | 6.843E-04 | 6.4109E-05 | -6.6553E-05 | 5.06893E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 0 mm | 0.0317 | mm | 0.006 | printed | table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 0.4375 mm.
- F-number: the text says f/EPD = 1.70.
- Field: the text gives P/H = 0.89 with P the distance from the object to the lens and H the height
  of the object. That makes H 3.60 mm. Rays from the height 0, 1.26, 2.52 and 3.60 mm through 80 %
  of the aperture meet within 8 micrometers at the image, at the heights 0, 0.214, 0.391 and 0.491
  mm. The text gives ImgH/f = 1.17, that is 0.51 mm for half of the sensor diagonal.
- The surface of the stop is the flat front face of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
