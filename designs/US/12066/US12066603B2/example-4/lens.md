# Endoscope objective, 11 elements, 0.96374 mm, f/3.8797

- lens: US12066603B2/example-4
- source: US12066603B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.96374 to 0.9929
- f_number: 3.8797 to 3.8945
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 11
elements and two aspheric surfaces. The focal length is 0.96374 mm at f/3.8797. The second lens unit
moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.14.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.96374 | 3.8797 | 17 | 0.28712 | 1.2911 |
| 2 | 0.9929 | 3.8945 | 3 | 1.03089 | 0.54733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 0.37 | 1.883 / 40.76 | element 1 |
| 2 | 1.8355 | 0.6 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.3651 | air |  |
| 5 | -6.0073 | 0.7484 | 1.883 / 40.76 | element 2 |
| 6 | 3.811 | 0.5388 | air |  |
| 7 | 2.9102 | 0.441 | 1.92286 / 18.9 | element 3 |
| 8 | 4.0476 | d8 | air |  |
| 9 | 2.4287 | 1.7001 | 1.497 / 81.54 | element 4 |
| 10 | 3.4681 | d10 | air |  |
| 11 | infinity | 0.0944 | air | stop |
| 12 | 1.7041 | 0.3825 | 1.883 / 40.76 | element 5, asphere |
| 13 | 5.1778 | 0.2781 | air | asphere |
| 14 | -29.888 | 0.3 | 1.883 / 40.76 | element 6 |
| 15 | 2.9929 | 0.6826 | 1.51633 / 64.14 | element 7 |
| 16 | -1.6314 | 0.1268 | air |  |
| 17 | -8.7698 | 1.5571 | 1.51633 / 64.14 | element 8 |
| 18 | -1.4188 | 0.3403 | 1.84666 / 23.78 | element 9 |
| 19 | 4.3711 | 0.6288 | air |  |
| 20 | 264.1515 | 0.7659 | 1.72916 / 54.68 | element 10 |
| 21 | -2.7702 | 0.1844 | air |  |
| 22 | 2.3631 | 0.6206 | 1.883 / 40.76 | element 11 |
| 23 | 3.9331 | 0.4 | air |  |
| 24 | infinity | 1.4 | 1.51633 / 64.14 | plate |
| 25 | infinity | 0.0411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.258E-02 | 5.3691E-02 | -3.8939E-03 |
| 13 | 0 | 1.2458E-01 | 7.6091E-02 | 4.8603E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.96374 | mm | 0.00385 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.9929 | mm | 0.00397 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.051712 |  | 0.00026 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.215244 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the glass 1.883 / 40.76 also for surface 4, the space behind the plane plate. With
  air there the printed focal lengths, magnifications and image distances follow, with glass not. So
  it is air here.
- Real rays from object points up to 65 degrees off the axis meet within 1.5 micrometers in the far
  setting and 2.8 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
