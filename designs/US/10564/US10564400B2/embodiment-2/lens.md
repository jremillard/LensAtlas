# Miniature camera lens, 6 elements, 4.036 mm, f/2

- lens: US10564400B2/embodiment-2
- source: US10564400B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.036
- f_number: 2
- half_field_deg: 41.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.036 mm at f/2, with a half field of 41.03
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.266 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.849 | 0.268 | 1.9885 / 56.3 | element 1, asphere |
| 2 | 2.113 | 0.301 | air | asphere |
| 3 | 3.262 | 0.352 | 2.0831 / 56.8 | element 2, asphere |
| 4 | 4.818 | 0.34 | air | asphere |
| 5 | 21.989 | 0.357 | 1.6616 / 21 | element 3, asphere |
| 6 | 21.875 | 0.168 | air | asphere |
| 7 | -2.858 | 0.501 | 1.53 / 70 | element 4, asphere |
| 8 | -1.479 | 0.075 | air | asphere |
| 9 | -1.748 | 0.231 | 1.614 / 25.6 | element 5, asphere |
| 10 | -6.147 | 0.19 | air | asphere |
| 11 | 1.429 | 0.774 | 1.468 / 48.38 | element 6, asphere |
| 12 | 1.782729 | 0.724 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.45636 | -1.9603927E-02 | 8.197212E-03 | -1.110326E-02 | 1.3327216E-02 | -1.0083296E-02 | 2.899316E-03 | -5.7677E-04 |
| 2 | 0.60709 | -2.3293096E-02 | -1.862369E-03 | 8.686451E-03 | -8.06692E-04 | -1.280638E-02 | 8.182688E-03 | -1.65582E-03 |
| 3 | -8.756 | 4.930058E-03 | -3.7085766E-02 | 3.436121E-03 | 3.706246E-02 | -7.1874814E-02 | 3.3587832E-02 | -2.63418E-03 |
| 4 | 11.924 | -5.4806049E-02 | -3.047292E-02 | -3.5834876E-02 | 5.9267101E-02 | -6.7426693E-02 | 2.7664027E-02 | -1.609566E-03 |
| 5 | 0 | -8.0412317E-02 | -3.4539496E-02 | -5.9800014E-02 | -6.744771E-03 | 2.8770121E-02 | 3.996465E-03 | -1.964043E-03 |
| 6 | 0 | -4.5921484E-02 | 4.0373743E-02 | -1.3833777E-01 | 1.5359602E-01 | -8.7152202E-02 | 2.1016074E-02 | 1.33878E-07 |
| 7 | 3.3402 | -4.1947046E-02 | 5.1257843E-02 | 7.5204069E-02 | -5.6266513E-02 | -1.1231988E-02 | 2.0954775E-02 | -4.419485E-03 |
| 8 | -0.34786 | 8.879074E-03 | -3.4680194E-02 | 6.2767973E-02 | -3.6069545E-02 | 1.8498748E-02 | -2.774827E-03 | 5.41833E-05 |
| 9 | -14.001 | 8.735072E-03 | -1.9283333E-01 | 3.6026966E-01 | -4.3268132E-01 | 3.0117413E-01 | -1.1157612E-01 | 1.6984034E-02 |
| 10 | -105.72 | -1.5930766E-01 | 2.3688279E-01 | -2.5779348E-01 | 1.713256E-01 | -6.3751251E-02 | 1.24E-02 | -9.84E-04 |
| 11 | -12.592 | -1.5930766E-01 | 3.1140553E-02 | -2.240038E-03 | -2.72275E-04 | 1.39E-05 | 7.66E-06 | -7.04E-07 |
| 12 | -6.4422 | -1.0942949E-01 | 1.6049778E-02 | -2.988176E-03 | 3.18329E-04 | -1.76E-05 | 3.99E-07 | -5.69E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.036 | mm | 0.0161 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15930766), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
