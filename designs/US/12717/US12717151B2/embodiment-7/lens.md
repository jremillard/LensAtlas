# Ultra wide-angle camera lens, 8 elements, 1.39 mm

- lens: US12717151B2/embodiment-7
- source: US12717151B2
- example: Embodiment 7, second optical system, in text.md
- type: ultra wide-angle camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.39
- f_number: not given
- half_field_deg: 106
- wavelength_um: 0.5876
- reading: AI

## Description

A ultra wide-angle camera lens by Zhejiang Sunny Optics from the patent "Virtual reality apparatus".
It has 8 elements and 14 aspheric surfaces. The focal length is 1.39 mm, with a half field of 106
degrees. It is the camera of a headset and looks at the surroundings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4750 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 1.06.
- Half field: 106 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6597 | 0.2677 | 1.6 / 61.6 | element 1 |
| 2 | 2.2298 | 1.7397 | air |  |
| 3 | 8.6153 | 0.285 | 1.49 / 70.4 | element 2, asphere |
| 4 | 1.8291 | 1.0904 | air | asphere |
| 5 | -32.9125 | 1.0353 | 1.75 / 31 | element 3, asphere |
| 6 | -6.0462 | 0.3429 | air | asphere |
| 7 | infinity | 0.2995 | air | stop |
| 8 | 5.8605 | 0.7534 | 1.7 / 49.2 | element 4, asphere |
| 9 | -2.1404 | 0.0285 | air | asphere |
| 10 | 10.0092 | 0.2539 | 1.76 / 27.6 | element 5, asphere |
| 11 | 1.7836 | 0.2463 | air | asphere |
| 12 | -2.8679 | 0.8075 | 1.61 / 60.8 | element 6, asphere |
| 13 | -3.6196 | 0.0285 | air | asphere |
| 14 | 1.7242 | 1.7985 | 1.6 / 61.2 | element 7, asphere |
| 15 | -2.9927 | 0.084 | air | asphere |
| 16 | -1.4132 | 0.2847 | 1.76 / 27.6 | element 8, asphere |
| 17 | -2.639 | 1.1043 | air | asphere |
| 18 | infinity | 0.1995 | 1.52 / 64.17 | plane plate |
| 19 | infinity | 0.4655 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -33.5619 | 8.9298E-02 | -5.4309E-02 | 2.2149E-02 | -6.3682E-03 | 1.168E-03 | -1.1917E-04 | 5.1661E-06 |
| 4 | 0.1798 | 1.0247E-01 | -3.8395E-02 | -4.5302E-03 | 8.1931E-03 | 1.9099E-03 | -4.0485E-03 | 1.0603E-03 |
| 5 | -99.9 | -2.0096E-02 | -3.2065E-03 | -9.5992E-03 | 1.287E-02 | -1.103E-02 | 4.6511E-03 | -7.6454E-04 |
| 6 | -3.3537 | -3.3965E-02 | 1.011E-02 | -3.0157E-02 | 3.9085E-02 | -2.627E-02 | 8.8194E-03 | -1.1369E-03 |
| 8 | -0.8256 | -1.7583E-03 | -1.7643E-02 | 1.5077E-02 | -6.9004E-03 | -4.2219E-04 | 1.6891E-03 | -4.4624E-04 |
| 9 | 0.0356 | 9.8444E-02 | -4.4437E-02 | 1.3198E-02 | 1.689E-03 | -8.8315E-03 | 5.3311E-03 | -1.0075E-03 |
| 10 | -26.0241 | -2.3813E-01 | 1.4589E-01 | 6.9229E-03 | -7.4235E-02 | 4.3334E-02 | -1.0024E-02 | 7.5499E-04 |
| 11 | -1.0773 | -2.0844E-01 | 1.4023E-01 | -6.2861E-02 | 1.7298E-02 | -2.7494E-03 | 2.293E-04 | -9.3904E-06 |
| 12 | 0.0545 | 3.4993E-01 | -3.3086E-01 | 2.0183E-01 | -7.8038E-02 | 1.8841E-02 | -2.6066E-03 | 1.5898E-04 |
| 13 | -0.0513 | 1.0765E-02 | -3.822E-02 | 3.5533E-02 | -2.1289E-02 | 7.7995E-03 | -1.5001E-03 | 1.173E-04 |
| 14 | -1.0451 | -8.8282E-02 | 4.5396E-02 | -2.0367E-02 | 6.2777E-03 | -1.1803E-03 | 1.2359E-04 | -5.5793E-06 |
| 15 | -0.7712 | -3.1592E-02 | 2.2121E-02 | -7.4006E-03 | 1.5974E-03 | -2.1927E-04 | 1.8806E-05 | -7.99E-07 |
| 16 | -1.0172 | 1.8244E-01 | -1.0551E-01 | 4.1941E-02 | -1.0852E-02 | 1.7009E-03 | -1.4513E-04 | 5.1556E-06 |
| 17 | -0.6022 | 1.9951E-01 | -9.3892E-02 | 2.9126E-02 | -6.1129E-03 | 8.153E-04 | -6.0967E-05 | 1.9044E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.03 | printed | Table 16 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 4750 mm | 0.4655 | mm | 0.05 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths of all eight elements in Table 16; the ones from this table
  agree within about 1 percent. The indices have only two decimals and seem to be cut off, not
  rounded (the same plastic is 1.546 elsewhere in the patent and 1.54 here). That makes the focal
  length about 1 percent longer than printed and moves the image by 0.03 to 0.04 mm.
- The first optical systems of the patent (Embodiments 1 to 4, folded headset eyepieces) are not in
  LensAtlas: their aspheric terms are given for a scaled height, and the text does not say the
  scale.
- The table was read by an AI from the text of the patent and traced before it was taken.
